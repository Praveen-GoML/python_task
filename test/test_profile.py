import cProfile
import io
import pstats
import pytest

from schemas.ticket_schema import TicketCreateRequest, TicketUpdateRequest
from services.ticket_service import TicketService
from test.test_ticket import InMemoryTicketRepository


@pytest.fixture
def ticket_service():
    repository = InMemoryTicketRepository()
    return TicketService(repository)


@pytest.mark.asyncio
async def test_profile_ticket_service_performance(ticket_service):
    """Profiles batch creation, retrieval, updates, and filtering operations using cProfile."""
    profiler = cProfile.Profile()
    profiler.enable()

    # 1. Profile Batch Ticket Creation (100 items)
    created_ticket_ids = []
    for i in range(100):
        request = TicketCreateRequest(
            title=f"Performance Ticket {i}",
            description=f"Profiling automated ticket payload description for ticket index {i}",
            priority="HIGH" if i % 2 == 0 else "LOW",
            status="OPEN" if i % 3 == 0 else "IN_PROGRESS",
        )
        ticket = await ticket_service.create_ticket(request)
        created_ticket_ids.append(ticket.id)

    # 2. Profile Batch Read & Filtering
    all_tickets = await ticket_service.get_all_tickets()
    assert len(all_tickets) == 100

    filtered_high_priority = await ticket_service.filter_tickets(priority="HIGH")
    assert len(filtered_high_priority) == 50

    # 3. Profile Batch Update Operations
    for ticket_id in created_ticket_ids[:50]:
        update_req = TicketUpdateRequest(
            title="Updated Profiling Title",
            description="Updated description after performance benchmarking",
            priority="MEDIUM",
            status="RESOLVED",
        )
        await ticket_service.update_ticket(ticket_id, update_req)

    # 4. Profile Batch Delete Operations
    for ticket_id in created_ticket_ids[50:]:
        await ticket_service.delete_ticket(ticket_id)

    profiler.disable()

    # Save binary profile data to .prof file (compatible with SnakeViz, gprof2dot, etc.)
    prof_filename = "profile_results.prof"
    profiler.dump_stats(prof_filename)

    # Capture performance stats summary text
    stream = io.StringIO()
    stats = pstats.Stats(profiler, stream=stream).sort_stats("cumulative")
    stats.print_stats(20)

    print("\n================ PROFILE SUMMARY ================")
    print(stream.getvalue()[:1200])
    print(f"\nSaved profile dump to: {prof_filename}")

    remaining_tickets = await ticket_service.get_all_tickets()
    assert len(remaining_tickets) == 50
