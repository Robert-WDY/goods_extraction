from pydantic import BaseModel


class ReviewTask(BaseModel):
    task_id: str
    candidate_id: str
    reason: str
    priority: int = 5
    status: str = "open"
