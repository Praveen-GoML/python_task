import uuid
import pytest
from datetime import datetime, timezone
from uuid import UUID

from exceptions import TicketNotFoundException
from models.ticket import Ticket
from schemas.ticket_schema import TicketCreateRequest, TicketUpdateRequest
from services.ticket_service import TicketService


class InMemoryTicketRepository:
    """Fake repository for unit testing."""

    def __init__(self):
        self.tickets: dict[UUID, Ticket] = {}

    async def create_ticket(self, request: TicketCreateRequest):
        ticket_id = uuid.uuid4()

        ticket = Ticket(
            id=ticket_id,
            title=request.title,
            description=request.description,
            priority=request.priority,
            status=request.status,
            created_at=datetime.now(timezone.utc),
        )

        self.tickets[ticket_id] = ticket
        return ticket

    async def get_all_tickets(self):
        return list(self.tickets.values())

    async def get_ticket_by_id(self, ticket_id):
        return self.tickets.get(ticket_id)

    async def update_ticket(self, ticket_id, request):
        ticket = self.tickets.get(ticket_id)

        if not ticket:
            return None

        ticket.title = request.title
        ticket.description = request.description
        ticket.priority = request.priority
        ticket.status = request.status

        return ticket

    async def delete_ticket(self, ticket_id):
        if ticket_id in self.tickets:
            del self.tickets[ticket_id]
            return True

        return False

    async def filter_tickets(self, status=None, priority=None):
        tickets = list(self.tickets.values())

        if status:
            tickets = [
                t for t in tickets
                if t.status == status
            ]

        if priority:
            tickets = [
                t for t in tickets
                if t.priority == priority
            ]

        return tickets


@pytest.fixture
def ticket_service():
    repository = InMemoryTicketRepository()
    return TicketService(repository)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "title, description, priority, status",
    [
        ("Fix login bug", "Users cannot log in to their accounts", "HIGH", "OPEN"),
        ("Database issue", "Connection pooling timeout error", "MEDIUM", "IN_PROGRESS"),
        ("UI Alignment", "Fix header alignment on mobile screens", "LOW", "RESOLVED"),
    ],
)
async def test_create_ticket_success(ticket_service, title, description, priority, status):
    request = TicketCreateRequest(
        title=title,
        description=description,
        priority=priority,
        status=status,
    )

    ticket = await ticket_service.create_ticket(request)

    assert ticket.id is not None
    assert ticket.title == title
    assert ticket.description == description
    assert ticket.priority == priority
    assert ticket.status == status


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "title, description, priority, status",
    [
        ("Database issue", "Connection pooling timeout error", "HIGH", "OPEN"),
        ("API latency", "Response time exceeds SLA", "MEDIUM", "IN_PROGRESS"),
    ],
)
async def test_get_ticket_by_id(ticket_service, title, description, priority, status):
    request = TicketCreateRequest(
        title=title,
        description=description,
        priority=priority,
        status=status,
    )

    created_ticket = await ticket_service.create_ticket(request)

    ticket = await ticket_service.get_ticket_by_id(created_ticket.id)

    assert ticket is not None
    assert ticket.id == created_ticket.id
    assert ticket.title == title
    assert ticket.description == description


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "initial_data, update_data",
    [
        (
            {
                "title": "Old title",
                "description": "Old description text",
                "priority": "LOW",
                "status": "OPEN",
            },
            {
                "title": "Updated title",
                "description": "Updated description text",
                "priority": "HIGH",
                "status": "RESOLVED",
            },
        ),
        (
            {
                "title": "Bug 101",
                "description": "System crash on load",
                "priority": "HIGH",
                "status": "OPEN",
            },
            {
                "title": "Bug 101 fixed",
                "description": "Resolved memory leak",
                "priority": "MEDIUM",
                "status": "IN_PROGRESS",
            },
        ),
    ],
)
async def test_update_ticket(ticket_service, initial_data, update_data):
    create_request = TicketCreateRequest(**initial_data)
    ticket = await ticket_service.create_ticket(create_request)

    update_request = TicketUpdateRequest(**update_data)
    updated = await ticket_service.update_ticket(ticket.id, update_request)

    assert updated.title == update_data["title"]
    assert updated.description == update_data["description"]
    assert updated.priority == update_data["priority"]
    assert updated.status == update_data["status"]


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "title, description, priority, status",
    [
        ("Delete me", "This ticket should be deleted", "LOW", "OPEN"),
        ("Temporary ticket", "To be cleaned up after test", "HIGH", "IN_PROGRESS"),
    ],
)
async def test_delete_ticket(ticket_service, title, description, priority, status):
    request = TicketCreateRequest(
        title=title,
        description=description,
        priority=priority,
        status=status,
    )

    ticket = await ticket_service.create_ticket(request)

    result = await ticket_service.delete_ticket(ticket.id)

    assert result is True

    with pytest.raises(TicketNotFoundException):
        await ticket_service.get_ticket_by_id(ticket.id)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "filter_kwargs, expected_count, expected_titles",
    [
        ({"priority": "HIGH"}, 1, ["Bug 1"]),
        ({"status": "RESOLVED"}, 1, ["Bug 3"]),
        ({"priority": "LOW", "status": "OPEN"}, 1, ["Bug 2"]),
        ({"priority": "HIGH", "status": "RESOLVED"}, 0, []),
    ],
)
async def test_filter_tickets(ticket_service, filter_kwargs, expected_count, expected_titles):
    await ticket_service.create_ticket(
        TicketCreateRequest(
            title="Bug 1",
            description="First high priority bug",
            priority="HIGH",
            status="OPEN",
        )
    )

    await ticket_service.create_ticket(
        TicketCreateRequest(
            title="Bug 2",
            description="Second low priority bug",
            priority="LOW",
            status="OPEN",
        )
    )

    await ticket_service.create_ticket(
        TicketCreateRequest(
            title="Bug 3",
            description="Third resolved bug",
            priority="LOW",
            status="RESOLVED",
        )
    )

    result = await ticket_service.filter_tickets(**filter_kwargs)

    assert len(result) == expected_count
    actual_titles = [t.title for t in result]
    assert actual_titles == expected_titles