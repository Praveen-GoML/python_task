from uuid import UUID

from exceptions import TicketNotFoundException

from repositories.ticket_repository import TicketRepository

from schemas.ticket_schema import (
    TicketCreateRequest,
    TicketUpdateRequest,
)


class TicketService:

    def __init__(
        self,
        repository: TicketRepository
    ):
        self.repository = repository


    async def create_ticket(
        self,
        request: TicketCreateRequest
    ):
        return await self.repository.create_ticket(request)


    async def get_all_tickets(self):

        return await self.repository.get_all_tickets()


    async def get_ticket_by_id(
        self,
        ticket_id: UUID
    ):

        ticket = await self.repository.get_ticket_by_id(
            ticket_id
        )

        if ticket is None:
            raise TicketNotFoundException(ticket_id)

        return ticket


    async def update_ticket(
        self,
        ticket_id: UUID,
        request: TicketUpdateRequest
    ):

        ticket = await self.repository.update_ticket(
            ticket_id,
            request
        )

        if ticket is None:
            raise TicketNotFoundException(ticket_id)

        return ticket


    async def delete_ticket(
        self,
        ticket_id: UUID
    ):

        deleted = await self.repository.delete_ticket(
            ticket_id
        )

        if not deleted:
            raise TicketNotFoundException(ticket_id)

        return True


    async def filter_tickets(
        self,
        status: str | None = None,
        priority: str | None = None
    ):

        return await self.repository.filter_tickets(
            status,
            priority
        )