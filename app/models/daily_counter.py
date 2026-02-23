from datetime import datetime
from app.database import db


class DailyCounter(db.Model):
    __tablename__ = "daily_counters"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, unique=True, nullable=False)
    last_number = db.Column(db.Integer, nullable=False, default=0)
    def __repr__(self):
        return f"<Counter {self.date} - {self.last_number}>"