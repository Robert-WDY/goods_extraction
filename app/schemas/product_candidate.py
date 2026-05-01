from pydantic import BaseModel, Field
from app.schemas.evidence import FieldEvidence


class SetItem(BaseModel):
    item_name: str
    quantity: int | None = None
    attributes: dict = {}


class ProductCandidate(BaseModel):
    candidate_id: str
    batch_id: str
    raw_file_id: str | None = None
    raw_name: str | None = None
    normalized_name: str | None = None
    category: str | None = None
    subcategory: str | None = None
    supplier: str | None = None
    brand: str | None = None
    model_code: str | None = None
    material: str | None = None
    spec: str | None = None
    size: str | None = None
    color: str | None = None
    price: float | None = None
    currency: str = "CNY"
    unit: str | None = None
    is_set: bool = False
    set_items: list[SetItem] = []
    image_ids: list[str] = []
    crop_image_ids: list[str] = []
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    status: str = "needs_review"  # auto_accepted / needs_review / rejected
    reason: str | None = None
    evidence: list[FieldEvidence] = []
