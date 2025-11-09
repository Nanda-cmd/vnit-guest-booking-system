from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import Booking, Room, db
import os
import re
from datetime import datetime
from werkzeug.utils import secure_filename

student_bp = Blueprint('student', __name__)

HOTELS = [
    "Hotel Orange Residency", "VNIT SmartStay", "The Urban Inn", "Sapphire Comforts", "Green Valley Hotel",
    "Harmony Suites", "CityScape Premier", "Metro Plaza Residency", "Paradise Grand Stay", "Blisspoint Hotel"
]

@student_bp.route('/dashboard')
@login_required
def dashboard():
    bookings = Booking.query.all()  # Or filter by current_user if needed
    return render_template('student_dashboard.html', bookings=bookings)

@student_bp.route('/book', methods=['GET', 'POST'])
@login_required
def book():
    rooms = Room.query.all()
    if request.method == 'POST':
        name = request.form['main_name'].strip()
        age = request.form['age'].strip()
        phone = request.form['phone'].strip()
        aadhar = request.form['aadhar'].strip()
        guest_email = request.form['guest_email'].strip()
        faculty_email = request.form['faculty_email'].strip()
        num_males = int(request.form['num_males'])
        num_females = int(request.form['num_females'])
        requested_ac = request.form.get('requested_ac') == 'ac'
        requested_floor = request.form['requested_floor']
        check_in = datetime.strptime(request.form['check_in'], "%Y-%m-%d").date()
        check_out = datetime.strptime(request.form['check_out'], "%Y-%m-%d").date()
        num_rooms = int(request.form['num_rooms'])
        # VALIDATION...
        if not re.match(r'^[A-Za-z ]+$', name):
            flash('Invalid name!', 'error'); return redirect('/student/book')
        if not age.isdigit() or not (18 <= int(age) <= 120):
            flash('Invalid age!', 'error'); return redirect('/student/book')
        if not re.fullmatch(r'^[6-9]\d{9}$', phone):
            flash('Invalid phone!', 'error'); return redirect('/student/book')
        if not re.fullmatch(r'\d{12}', aadhar):
            flash('Invalid Aadhar!', 'error'); return redirect('/student/book')
        if num_rooms > 7:
            flash('Peak period detected. Please book early—availability may be limited!', 'warning')
        matched_rooms = Room.query.filter_by(is_ac=requested_ac, floor=requested_floor).all()
        available_rooms = []
        for r in matched_rooms:
            overlap = Booking.query.filter(
                Booking.room_id==r.id,
                Booking.check_out>=check_in,
                Booking.check_in<=check_out,
                Booking.status.in_(['Pending','FacultyApproved','PaymentPending','Confirmed'])
            ).first()
            if not overlap:
                available_rooms.append(r)
        if len(available_rooms) < num_rooms:
            flash('No guest house rooms available. Here are some hotels:', 'error')
            return render_template('booking_form.html', hotels=HOTELS, rooms=rooms)
        price_per_night = 800 if requested_ac else 500
        nights = max((check_out-check_in).days, 1)
        price = price_per_night * nights * num_rooms
        booked_rooms = available_rooms[:num_rooms]
        for r in booked_rooms:
            booking = Booking(
                main_name=name, age=int(age), phone=phone, aadhar=aadhar, num_males=num_males, num_females=num_females, requested_ac=requested_ac,
                requested_floor=requested_floor, check_in=check_in, check_out=check_out, room_id=r.id, status='Pending', price=price, guest_email=guest_email, faculty_email=faculty_email
            )
            db.session.add(booking)
            db.session.commit()
        flash(f"Booking request submitted for {num_rooms} room(s). Await approval.", "success")
        return redirect('/student/dashboard')
    return render_template('booking_form.html', hotels=None, rooms=rooms)

# PAYMENT ROUTE (for screenshot upload and faculty approval)
@student_bp.route('/pay/<int:booking_id>', methods=['GET', 'POST'])
@login_required
def pay(booking_id):
    booking = Booking.query.get(booking_id)
    # Only show/pay if faculty approved
    if booking.status != 'FacultyApproved':
        flash("You can't pay until your booking is approved by faculty.", 'error')
        return redirect('/student/dashboard')
    if request.method == 'POST':
        file = request.files.get('payment_ss')
        if file and file.filename:
            # Make filename unique and safe
            filename = secure_filename(f'payment_{booking_id}_{file.filename}')
            payments_dir = os.path.join('static', 'payments')
            os.makedirs(payments_dir, exist_ok=True)
            filepath = os.path.join(payments_dir, filename)
            file.save(filepath)
            booking.payment_filename = filename
            booking.status = 'PaymentPending'
            db.session.commit()
            flash('Payment screenshot uploaded! Awaiting faculty payment approval.', 'success')
            return redirect('/student/dashboard')
    return render_template('payment.html', booking=booking, qr_img='qr.png')
