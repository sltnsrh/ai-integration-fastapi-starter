from fastapi import FastAPI

from app.api.routes.chat import router as chat_router
from app.api.routes.summary import router as summary_router

app = FastAPI(title="AI Integration Starter", version="0.1.0")

app.include_router(summary_router, prefix="/summarize", tags=["Summary"])
app.include_router(chat_router, prefix="/chat", tags=["Chat"])
