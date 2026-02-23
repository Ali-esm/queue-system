from app.database import db
from app.models.ticket import Ticket
from app.models.daily_counter import DailyCounter
from datetime import date


def test_create_ticket(app):
    ticket = Ticket(
        ticket_number=1,
        date=date.today()
    )

    db.session.add(ticket)
    db.session.commit()

    saved_ticket = Ticket.query.first()

    assert saved_ticket is not None
    assert saved_ticket.ticket_number == 1
    assert saved_ticket.status == "waiting"

def test_create_daily_counter(app):
    counter = DailyCounter(
        date=date.today(),
        last_number=5
    )

    db.session.add(counter)
    db.session.commit()

    saved_counter = DailyCounter.query.first()

    assert saved_counter is not None
    assert saved_counter.last_number == 5

import pytest
from sqlalchemy.exc import IntegrityError


def test_unique_date_constraint(app):
    counter1 = DailyCounter(date=date.today(), last_number=1)
    counter2 = DailyCounter(date=date.today(), last_number=2)

    db.session.add(counter1)
    db.session.commit()

    db.session.add(counter2)

    with pytest.raises(IntegrityError):
        db.session.commit()