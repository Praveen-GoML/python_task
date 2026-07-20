from models.ticket import Ticket


db=[]
ticket_id=1

def createTicket(request):
    global ticket_id
    ticket=Ticket(ticket_id,request.title,request.priority,request.status)
    db.append(ticket)
    ticket_id+=1

    return ticket


def getAllTickets():
    return db

def getTicketById(ticket_id):
    for ticket in db:
        if ticket.ticket_id==ticket_id:
            return ticket
    return None
def updateTicket(id, request):
    for ticet in db:

        if ticet.id==id:
            ticet.title=request.title
            ticet.priority = request.priority
            ticet.status = request.status
    return None
def deleteTicket(ticket_id):

    for ticket in db:
        if ticket.ticket_id == id:
            db.remove(ticket)
            return True

    return False

def filterTickets(status=None, priority=None):

    filteredTickets = db

    if status:
        filteredTickets = [
            ticket for ticket in filteredTickets
            if ticket.status.lower() == status.lower()
        ]

    if priority:
        filteredTickets = [
            ticket for ticket in filteredTickets
            if ticket.priority.lower() == priority.lower()
        ]

    return filteredTickets
