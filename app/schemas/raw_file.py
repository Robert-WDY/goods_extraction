from pydantic import BaseModel, Field


class RawFile(BaseModel):
    raw_file_id: str
    batch_id: str
    original_path: str
    decoded_path: str
    file_type: str
    business_type: str | None = None
    extension: str | None = None
    size_bytes: int = 0
    file_hash: str | None = None
    storage_uri: str | None = None
    status: str = "registered"
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)
