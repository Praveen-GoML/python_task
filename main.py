from fastapi import FastAPI, HTTPException
from core.config import settings
from schemas.ticketSchema import TicketRequest

from services.ticketService import (
    createTicket,
    getAllTickets,
    getTicketById,
    updateTicket,
    deleteTicket,
filterTickets
)


app = FastAPI()

appName=settings.APP_NAME
@app.get("/")
def home():
    return {
        "message": appName
    }


#
@app.post("/tickets")
def createTicketApi(ticketRequest: TicketRequest):
    return createTicket(ticketRequest)


@app.get("/tickets")
def getTickets():
    return getAllTickets()



@app.get("/tickets/{id}")
def getTicket(id: int):

    ticket = getTicketById(id)

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket



@app.put("/tickets/{id}")
def updateTicketApi(id: int, ticketRequest: TicketRequest):

    ticket = updateTicket(id, ticketRequest)

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket



@app.delete("/tickets/{id}")
def deleteTicketApi(id: int):

    deleted = deleteTicket(id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return {
        "message": "Ticket deleted successfully"
    }

@app.get("/filter_tickets")
def getTickets(
    status: str | None = None,
    priority: str | None = None
):

    return filterTickets(status, priority)