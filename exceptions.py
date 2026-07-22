class TicketNotFoundException(Exception):

    def __init__(self, ticket_id):
        self.ticket_id = ticket_id
