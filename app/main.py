from fastapi import FastAPI

from app.api.routes.summary import router as summary_router

app = FastAPI(title="AI Integration Starter", version="0.1.0")

app.include_router(summary_router, prefix="/summary", tags=["Summary"])
