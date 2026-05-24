from fastapi import APIRouter

from app.schemas.summary import SummarizeRequest, SummarizeResponse
from app.services.summary_service import summarize_text

router = APIRouter()


@router.post("", response_model=SummarizeResponse)
async def summarize(request: SummarizeRequest) -> SummarizeResponse:
    summary = await summarize_text(request.text)
    return SummarizeResponse(summary=summary)
