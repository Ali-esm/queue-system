from datetime import datetime
from app.database import db


class Ticket(db.Model):
    __tablename__ = "tickets"

    id = db.Column(db.Integer, primary_key=True)
    ticket_number = db.Column(db.Integer, nullable=False)
    date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    status = db.Column(
        db.String(20),
        default="waiting"
    )
    __table_args__ = (
    db.UniqueConstraint('date', 'ticket_number', name='unique_ticket_per_day'),
    )
    
    def __repr__(self):
        return f"<Ticket {self.ticket_number} - {self.date}>"
    