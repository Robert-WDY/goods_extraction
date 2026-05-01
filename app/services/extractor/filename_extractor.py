from __future__ import annotations
import re
from pathlib import Path
from app.schemas.evidence import FieldEvidence
from app.services.ingestion.file_registry import stable_id


class FilenameExtractor:
    MODEL_PATTERN = re.compile(r"(?<![A-Za-z0-9])([A-Z]{1,4}\d{2,6}(?:[-_][A-Z0-9]{1,6})*)", re.I)

    def extract(self, decoded_path: str, candidate_id: str | None = None) -> dict:
        filename = Path(decoded_path).stem
        model_codes = self.MODEL_PATTERN.findall(filename)
        fields: dict = {
            "raw_name": filename,
            "model_code": model_codes[0] if model_codes else None,
            "is_set": any(k in decoded_path for k in ["套装", "三件套", "情侣套装", "组合"]),
            "has_price_hint": any(k in decoded_path for k in ["价格", "报价", "供货价", "价目"]),
        }
        evidences = []
        for field, value in fields.items():
            if value:
                evidences.append(FieldEvidence(
                    evidence_id=stable_id("ev", f"{decoded_path}:{field}:{value}"),
                    candidate_id=candidate_id,
                    field_name=field,
                    extracted_value=str(value),
                    source_type="filename",
                    evidence_text=filename,
                    confidence=0.90 if field == "model_code" else 0.70,
                ))
        return {"fields": fields, "evidence": evidences}
