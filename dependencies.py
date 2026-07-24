import os
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from db.data_base import get_db
from repositories.ticket_repository import TicketRepository
from services.ticket_service import TicketService
from services.aws.bedrock_service import BedrockService, FakeBedrockService


def get_bedrock_service():
    if os.getenv("AWS_DEMO_MODE", "false").lower() in ("true", "1", "yes"):
        return FakeBedrockService()
    return BedrockService()

def get_ticket_repository(
    db: AsyncSession = Depends(get_db)
):
    return TicketRepository(db)


def get_ticket_service(
    repository: TicketRepository = Depends(get_ticket_repository)
):
    return TicketService(repository)