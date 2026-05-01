from pydantic import BaseModel


class Settings(BaseModel):
    storage_backend: str = "local"
    storage_root: str = "./storage"
    auto_accept_threshold: float = 0.85
    review_threshold: float = 0.60


settings = Settings()
