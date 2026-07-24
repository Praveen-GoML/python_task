from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.ticket import Ticket
from schemas.ticket_schema import (
    TicketCreateRequest,
    TicketUpdateRequest,
)


class TicketRepository:

    def __init__(self, db: AsyncSession):
        self.db = db


    async def create_ticket(
        self,
        request: TicketCreateRequest
    ) -> Ticket:

        ticket = Ticket(
            title=request.title,
            description=request.description,
            priority=request.priority,
            status=request.status
        )

        self.db.add(ticket)

        await self.db.commit()
        await self.db.refresh(ticket)

        return ticket


    async def get_all_tickets(self):

        result = await self.db.execute(
            select(Ticket)
        )

        return result.scalars().all()


    async def get_ticket_by_id(
        self,
        ticket_id: UUID
    ):

        result = await self.db.execute(
            select(Ticket).where(
                Ticket.id == ticket_id
            )
        )

        return result.scalar_one_or_none()


    async def update_ticket(
        self,
        ticket_id: UUID,
        request: TicketUpdateRequest
    ):

        ticket = await self.get_ticket_by_id(ticket_id)

        if ticket is None:
            return None


        ticket.title = request.title
        ticket.description = request.description
        ticket.priority = request.priority
        ticket.status = request.status


        await self.db.commit()
        await self.db.refresh(ticket)

        return ticket


    async def delete_ticket(
        self,
        ticket_id: UUID
    ):

        ticket = await self.get_ticket_by_id(ticket_id)

        if ticket is None:
            return False


        await self.db.delete(ticket)
        await self.db.commit()

        return True


    async def filter_tickets(
        self,
        status: str | None = None,
        priority: str | None = None
    ):

        query = select(Ticket)


        if status:
            query = query.where(
                Ticket.status == status
            )


        if priority:
            query = query.where(
                Ticket.priority == priority
            )


        result = await self.db.execute(query)

        return result.scalars().all()