from fastapi import APIRouter, Depends, HTTPException, status

from dependencies import get_bedrock_service
from schemas.aws.ticket_schema import SummarizeRequest, SummarizeResponse
from services.aws.bedrock_service import (
    BedrockService,
    BedrockServiceError,
    FakeBedrockService,
)

router = APIRouter(prefix="/ai", tags=["AI"])


@router.post("/summarize", response_model=SummarizeResponse)
def summarize_ticket(
        payload: SummarizeRequest,
        service: BedrockService=Depends(get_bedrock_service)):
    try:

        return service.summarize_ticket(payload.ticket_description)
    except BedrockServiceError as exc:
        print(exc)
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="The AI service is temporarily unavailable",
        ) from exc

