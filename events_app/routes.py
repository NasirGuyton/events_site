from flask import Blueprint, request, render_template, redirect, url_for, flash
from datetime import datetime
from events_app.models import Event, Guest
from events_app import db

main = Blueprint('main', __name__)

@main.route('/')
def index():
    events = Event.query.order_by(Event.date_and_time).all()
    return render_template('index.html', events=events)

@main.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        date = request.form.get('date')
        time = request.form.get('time')

        try:
            date_and_time = datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")
        except ValueError:
            return render_template('create.html', error="Incorrect date/time format.")

        new_event = Event(title=title, description=description, date_and_time=date_and_time)
        db.session.add(new_event)
        db.session.commit()

        flash("Event created successfully!")
        return redirect(url_for('main.index'))

    return render_template('create.html')

@main.route('/event/<int:event_id>', methods=['GET'])
def event_detail(event_id):
    event = Event.query.get_or_404(event_id)
    return render_template('event_detail.html', event=event)

@main.route('/event/<int:event_id>', methods=['POST'])
def rsvp(event_id):
    event = Event.query.get_or_404(event_id)
    guest_name = request.form.get('guest_name')
    is_returning = request.form.get('returning')

    if is_returning:
        guest = Guest.query.filter_by(name=guest_name).first()
        if not guest:
            return render_template('event_detail.html', event=event, error="Guest not found.")
        guest.events_attending.append(event)
    else:
        guest_email = request.form.get('email')
        guest_phone = request.form.get('phone')
        guest = Guest(name=guest_name, email=guest_email, phone=guest_phone)
        guest.events_attending.append(event)
        db.session.add(guest)

    db.session.commit()
    flash("RSVP successful!")
    return redirect(url_for('main.event_detail', event_id=event_id))

@main.route('/guest/<int:guest_id>')
def guest_detail(guest_id):
    guest = Guest.query.get_or_404(guest_id)
    return render_template('guest_detail.html', guest=guest)
