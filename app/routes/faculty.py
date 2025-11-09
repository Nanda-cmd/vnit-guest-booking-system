from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from ..models import Booking, db

faculty_bp = Blueprint('faculty', __name__)

@faculty_bp.route('/dashboard')
@login_required
def dashboard():
    bookings = Booking.query.filter_by(status='Pending').all()
    return render_template('faculty_dashboard.html', bookings=bookings)

@faculty_bp.route('/review/<int:booking_id>', methods=['GET', 'POST'])
@login_required
def review(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    if request.method == 'POST':
        action = request.form['action']
        remarks = request.form.get('remarks', '')
        if action == 'approve':
            booking.status = 'FacultyApproved'
        elif action == 'reject':
            booking.status = 'Rejected'
        booking.remarks = remarks
        db.session.commit()
        flash(f"Booking {action}ed successfully.", "success")
        return redirect(url_for('faculty.dashboard'))
    # Pass booking explicitly!
    return render_template('faculty_review.html', booking=booking)
