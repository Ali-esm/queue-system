from datetime import date
from sqlalchemy.exc import IntegrityError
from app.database import db
from app.repositories.ticket_repository import TicketRepository


class TicketService:

    @staticmethod
    def generate_ticket():
        today = date.today()

        try:
            counter = TicketRepository.get_daily_counter(today)

            if not counter:
                counter = TicketRepository.create_daily_counter(today)
                db.session.flush()

            new_number = TicketRepository.increment_counter(counter)

            ticket = TicketRepository.create_ticket(new_number, today)

            db.session.commit()

            return ticket

        except IntegrityError:
            db.session.rollback()
            raise