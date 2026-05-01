from pydantic import BaseModel, Field


class ImageAsset(BaseModel):
    image_id: str
    raw_file_id: str | None = None
    page_id: str | None = None
    image_type: str = "original"  # original / rendered_page / crop / thumbnail
    storage_uri: str | None = None
    width: int | None = None
    height: int | None = None
    phash: str | None = None
    blur_score: float | None = None
    quality_score: float | None = None
    ocr_confidence: float | None = None
    quality_status: str = "unknown"
