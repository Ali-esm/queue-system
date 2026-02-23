from datetime import date
from app.database import db
from app.repositories.ticket_repository import TicketRepository


def test_create_daily_counter(app):
    with app.app_context():
        today = date.today()

        counter = TicketRepository.create_daily_counter(today)
        db.session.commit()

        saved = TicketRepository.get_daily_counter(today)

        assert saved is not None
        assert saved.last_number == 0

def test_increment_counter(app):
    with app.app_context():
        today = date.today()

        counter = TicketRepository.create_daily_counter(today)
        db.session.commit()

        number = TicketRepository.increment_counter(counter)
        db.session.commit()

        assert number == 1
        assert counter.last_number == 1

def test_create_ticket(app):
    with app.app_context():
        today = date.today()

        ticket = TicketRepository.create_ticket(5, today)
        db.session.commit()

        assert ticket.id is not None
        assert ticket.ticket_number == 5
        assert ticket.date == today