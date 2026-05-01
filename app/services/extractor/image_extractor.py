from app.schemas.raw_file import RawFile
from app.schemas.product_candidate import ProductCandidate
from app.services.extractor.base import BaseExtractor
from app.services.extractor.filename_extractor import FilenameExtractor
from app.services.ingestion.file_registry import stable_id


class ImageExtractor(BaseExtractor):
    """图片抽取器。

    已实现：文件名候选抽取。
    待实现：OCR、VLM、多商品检测、裁剪、图片质量检测。
    """

    def extract(self, raw_file: RawFile, **kwargs) -> list[ProductCandidate]:
        candidate_id = stable_id("cand", raw_file.decoded_path)
        filename_result = FilenameExtractor().extract(raw_file.decoded_path, candidate_id=candidate_id)
        fields = filename_result["fields"]
        candidate = ProductCandidate(
            candidate_id=candidate_id,
            batch_id=raw_file.batch_id,
            raw_file_id=raw_file.raw_file_id,
            raw_name=fields.get("raw_name"),
            model_code=fields.get("model_code"),
            is_set=bool(fields.get("is_set")),
            confidence=0.55,
            status="needs_review",
            reason="image parser placeholder: only filename extraction is implemented",
            evidence=filename_result["evidence"],
        )
        return [candidate]
