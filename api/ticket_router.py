from uuid import UUID

from fastapi import APIRouter, Depends

from dependencies import get_ticket_service
from schemas.ticket_schema import (
    TicketCreateRequest,
    TicketUpdateRequest,
    TicketResponse,
)
from services.ticket_service import TicketService

router = APIRouter(
    prefix="/api/v1/tickets",
    tags=["Tickets"]
)


@router.post("/", response_model=TicketResponse)
async def create_ticket(
    request: TicketCreateRequest,
    service: TicketService = Depends(get_ticket_service)
):
    return await service.create_ticket(request)


@router.get("/", response_model=list[TicketResponse])
async def get_all_tickets(
    service: TicketService = Depends(get_ticket_service)
):
    return await service.get_all_tickets()


@router.get("/{ticket_id}", response_model=TicketResponse)
async def get_ticket_by_id(
    ticket_id: UUID,
    service: TicketService = Depends(get_ticket_service)
):
    return await service.get_ticket_by_id(ticket_id)


@router.put("/{ticket_id}", response_model=TicketResponse)
async def update_ticket(
    ticket_id: UUID,
    request: TicketUpdateRequest,
    service: TicketService = Depends(get_ticket_service)
):
    return await service.update_ticket(ticket_id, request)


@router.delete("/{ticket_id}")
async def delete_ticket(
    ticket_id: UUID,
    service: TicketService = Depends(get_ticket_service)
):
    return await service.delete_ticket(ticket_id)


@router.get("/filter/", response_model=list[TicketResponse])
async def filter_tickets(
    status: str | None = None,
    priority: str | None = None,
    service: TicketService = Depends(get_ticket_service)
):
    return await service.filter_tickets(status, priority)