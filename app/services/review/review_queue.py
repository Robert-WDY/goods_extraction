from app.schemas.product_candidate import ProductCandidate
from app.schemas.review import ReviewTask
from app.services.ingestion.file_registry import stable_id


class ReviewQueue:
    def build_tasks(self, candidates: list[ProductCandidate]) -> list[ReviewTask]:
        tasks: list[ReviewTask] = []
        for cand in candidates:
            if cand.status == "needs_review":
                tasks.append(ReviewTask(
                    task_id=stable_id("review", cand.candidate_id),
                    candidate_id=cand.candidate_id,
                    reason=cand.reason or "low confidence or incomplete fields",
                    priority=5,
                ))
        return tasks
