from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from db.data_base import get_db
from repositories.ticket_repository import TicketRepository
from services.ticket_service import TicketService


def get_ticket_repository(
    db: AsyncSession = Depends(get_db)
):
    return TicketRepository(db)


def get_ticket_service(
    repository: TicketRepository = Depends(get_ticket_repository)
):
    return TicketService(repository)