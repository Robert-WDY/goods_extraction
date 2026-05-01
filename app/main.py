from fastapi import FastAPI, UploadFile, File
from app.pipeline.orchestrator import IngestionOrchestrator

app = FastAPI(title="Goods Extraction Framework")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/upload")
async def upload_zip(file: UploadFile = File(...)):
    """MVP endpoint. 后期可改成异步任务。"""
    content = await file.read()
    orchestrator = IngestionOrchestrator()
    result = orchestrator.ingest_zip_bytes(content, source_name=file.filename)
    return result
