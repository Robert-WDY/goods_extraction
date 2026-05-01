from typing import Any
from pydantic import BaseModel, Field


class FieldEvidence(BaseModel):
    evidence_id: str
    candidate_id: str | None = None
    field_name: str
    extracted_value: str | None = None
    source_type: str  # filename / folder / ocr / excel / pdf / vlm / manual
    evidence_text: str | None = None
    image_id: str | None = None
    page_id: str | None = None
    bbox: dict[str, Any] | None = None
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
