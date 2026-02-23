from app.services.ticket_service import TicketService


def test_generate_ticket(app):
    with app.app_context():
        ticket = TicketService.generate_ticket()

        assert ticket.ticket_number == 1

def test_generate_multiple_tickets(app):
    with app.app_context():
        t1 = TicketService.generate_ticket()
        t2 = TicketService.generate_ticket()

        assert t1.ticket_number == 1
        assert t2.ticket_number == 2