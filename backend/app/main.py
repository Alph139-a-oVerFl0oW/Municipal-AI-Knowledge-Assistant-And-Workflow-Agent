from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.config import settings
from app.database.session import check_database

app = FastAPI(title="Municipal AI Knowledge Assistant", version="0.1.0")


@app.get("/")
def root():
    return {"message": "Municipal AI Knowledge Assistant is running"}


@app.get("/health")
def health():
    try:
        db = check_database()
    except Exception as exc:
        return JSONResponse(status_code=503, content={"status": "error", "detail": str(exc)})
    return {"status": "ok", **db, "embedding_model": settings.embedding_model}
