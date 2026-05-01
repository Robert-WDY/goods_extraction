from pathlib import Path
from app.schemas.raw_file import RawFile
from app.services.classifier.business_type_classifier import BusinessTypeClassifier
from app.services.classifier.file_type_classifier import FileTypeClassifier
from app.services.extractor.image_extractor import ImageExtractor
from app.services.extractor.pdf_extractor import PDFExtractor
from app.services.extractor.excel_extractor import ExcelExtractor
from app.services.extractor.ppt_extractor import PPTExtractor
from app.services.ingestion.file_registry import FileRegistry
from app.services.ingestion.zip_loader import ZipLoader
from app.services.normalization.category_mapper import CategoryMapper
from app.services.normalization.field_normalizer import FieldNormalizer
from app.services.dedup.merge_service import MergeService
from app.services.review.review_queue import ReviewQueue


class IngestionOrchestrator:
    def __init__(self):
        self.zip_loader = ZipLoader()
        self.registry = FileRegistry()
        self.file_type_classifier = FileTypeClassifier()
        self.business_type_classifier = BusinessTypeClassifier()
        self.category_mapper = CategoryMapper()
        self.field_normalizer = FieldNormalizer()
        self.extractors = {
            "image": ImageExtractor(),
            "pdf": PDFExtractor(),
            "spreadsheet": ExcelExtractor(),
            "presentation": PPTExtractor(),
        }

    def ingest_zip_bytes(self, data: bytes, source_name: str) -> dict:
        batch_id = self.registry.make_batch_id(source_name)
        entries = self.zip_loader.list_entries_from_bytes(data)
        raw_files: list[RawFile] = []
        candidates = []

        for entry in entries:
            file_type = self.file_type_classifier.classify(entry.decoded_path, entry.is_dir)
            business_type = self.business_type_classifier.classify(entry.decoded_path, file_type)
            raw = RawFile(
                raw_file_id=self.registry.make_file_id(entry.decoded_path),
                batch_id=batch_id,
                original_path=entry.raw_name,
                decoded_path=entry.decoded_path,
                file_type=file_type,
                business_type=business_type,
                extension=Path(entry.decoded_path).suffix.lower(),
                size_bytes=entry.size_bytes,
            )
            raw_files.append(raw)
            if entry.is_dir:
                continue
            extractor = self.extractors.get(file_type)
            if extractor:
                extracted = extractor.extract(raw)
                for cand in extracted:
                    cand.normalized_name = self.field_normalizer.normalize_name(cand.raw_name)
                    cand.model_code = self.field_normalizer.normalize_model_code(cand.model_code)
                    category, score = self.category_mapper.map_category(cand.normalized_name)
                    if category:
                        cand.category = category
                        cand.confidence = max(cand.confidence, score)
                    candidates.append(cand)

        products = MergeService().merge_candidates(candidates)
        review_tasks = ReviewQueue().build_tasks(candidates)
        return {
            "batch_id": batch_id,
            "raw_file_count": len([f for f in raw_files if f.file_type != "directory"]),
            "folder_count": len([f for f in raw_files if f.file_type == "directory"]),
            "candidate_count": len(candidates),
            "product_count": len(products),
            "review_task_count": len(review_tasks),
            "file_type_counts": self._count([f.file_type for f in raw_files if f.file_type != "directory"]),
        }

    @staticmethod
    def _count(values: list[str]) -> dict[str, int]:
        result: dict[str, int] = {}
        for v in values:
            result[v] = result.get(v, 0) + 1
        return result
