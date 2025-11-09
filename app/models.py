from .extensions import db
from flask_login import UserMixin
import datetime

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(10), nullable=False)
    name = db.Column(db.String(100))

class Room(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(3), unique=True)
    is_ac = db.Column(db.Boolean)
    floor = db.Column(db.String(1))
    number = db.Column(db.Integer)

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    main_name = db.Column(db.String(60))
    age = db.Column(db.Integer)
    phone = db.Column(db.String(10))
    aadhar = db.Column(db.String(12))
    num_males = db.Column(db.Integer)
    num_females = db.Column(db.Integer)
    requested_ac = db.Column(db.Boolean)
    requested_floor = db.Column(db.String(1))
    check_in = db.Column(db.Date)
    check_out = db.Column(db.Date)
    room_id = db.Column(db.Integer, db.ForeignKey('room.id'))
    status = db.Column(db.String(20), default='Pending')
    price = db.Column(db.Integer, default=0)
    payment_filename = db.Column(db.String(200))
    payment_approved = db.Column(db.Boolean, default=False)
    guest_email = db.Column(db.String(120))
    faculty_email = db.Column(db.String(120))
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)