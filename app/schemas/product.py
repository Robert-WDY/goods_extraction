from pydantic import BaseModel, Field


class Product(BaseModel):
    product_id: str
    normalized_name: str
    raw_names: list[str] = []
    category: str | None = None
    subcategory: str | None = None
    supplier: str | None = None
    brand: str | None = None
    model_code: str | None = None
    material: str | None = None
    spec: str | None = None
    price: float | None = None
    currency: str = "CNY"
    unit: str | None = None
    is_set: bool = False
    candidate_ids: list[str] = []
    image_ids: list[str] = []
    overall_confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    review_status: str = "pending"
