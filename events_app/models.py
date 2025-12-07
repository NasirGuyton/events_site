from events_app import db

from datetime import datetime

guest_event_table = db.Table(
    'guest_event',
    db.Column('event_id', db.Integer, db.ForeignKey('event.id'), primary_key=True),
    db.Column('guest_id', db.Integer, db.ForeignKey('guest.id'), primary_key=True)
)

class Guest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    events_attending = db.relationship(
        'Event',
        secondary=guest_event_table,
        back_populates='guests'
    )

    def __repr__(self):
        return f"<Guest {self.name}>"

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.String(500))
    date_and_time = db.Column(db.DateTime, default=datetime.utcnow)
    guests = db.relationship(
        'Guest',
        secondary=guest_event_table,
        back_populates='events_attending'
    )

    

    def __repr__(self):
        return f"<Event {self.title} on {self.date_and_time}>"
