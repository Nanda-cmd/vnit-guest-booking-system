from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from werkzeug.security import generate_password_hash
from ..models import Booking, User, Room, db

admin_bp = Blueprint('admin', __name__)

def admin_only(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash("Admins only!", "error")
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated

@admin_bp.route('/dashboard')
@login_required
@admin_only
def dashboard():
    bookings = Booking.query.all()
    users = User.query.all()
    rooms = Room.query.all()
    return render_template('admin_dashboard.html', bookings=bookings, users=users, rooms=rooms)

@admin_bp.route('/analytics')
@login_required
@admin_only
def analytics():
    from sqlalchemy import func
    status_counts = db.session.query(Booking.status, func.count(Booking.id)).group_by(Booking.status).all()
    return render_template('admin_analytics.html', status_counts=status_counts)

@admin_bp.route('/history')
@login_required
@admin_only
def history():
    logs = Booking.query.order_by(Booking.created_at.desc()).all()
    return render_template('admin_history.html', logs=logs)

@admin_bp.route('/digirecords')
@login_required
@admin_only
def digirecords():
    return render_template('digirecords.html')

@admin_bp.route('/rooms', methods=['GET', 'POST'])
@login_required
@admin_only
def rooms():
    if request.method == 'POST':
        code = request.form['code']
        is_ac = request.form.get('is_ac') == 'on'
        floor = request.form['floor']
        number = int(request.form['number'])
        db.session.add(Room(code=code, is_ac=is_ac, floor=floor, number=number))
        db.session.commit()
        flash("Room added.", "success")
        return redirect(url_for('admin.rooms'))
    rooms = Room.query.all()
    return render_template('admin_rooms.html', rooms=rooms)

@admin_bp.route('/add_faculty', methods=['GET', 'POST'])
@login_required
@admin_only
def add_faculty():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        name = request.form['name'].strip()
        if User.query.filter_by(username=username).first():
            flash('Faculty username exists.', 'error')
            return redirect(url_for('admin.add_faculty'))
        faculty = User(
            username=username,
            password=generate_password_hash(password),
            role='faculty',
            name=name
        )
        db.session.add(faculty)
        db.session.commit()
        flash('Faculty created!', 'success')


        
        return redirect(url_for('admin.dashboard'))
    return render_template('admin_add_faculty.html')
