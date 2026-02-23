from datetime import date
from app.database import db
from app.models.ticket import Ticket
from app.models.daily_counter import DailyCounter


class TicketRepository:

    @staticmethod
    def get_daily_counter(today: date):
        return DailyCounter.query.filter_by(date=today).first()


    @staticmethod
    def create_daily_counter(today: date):
        counter = DailyCounter(date=today, last_number=0)
        db.session.add(counter)
        return counter


    @staticmethod
    def increment_counter(counter: DailyCounter):
        counter.last_number += 1
        return counter.last_number


    @staticmethod
    def create_ticket(ticket_number: int, today: date):
        ticket = Ticket(
            ticket_number=ticket_number,
            date=today
        )
        db.session.add(ticket)
        return ticket