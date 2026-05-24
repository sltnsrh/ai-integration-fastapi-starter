from pydantic import BaseModel, Field


class SummarizeRequest(BaseModel):
    text: str = Field(min_length=20)


class SummarizeResponse(BaseModel):
    summary: str
