from .models import Booking, db

def rooms_available(guesthouse, date_from, date_to, rooms):
    booked = db.session.query(db.func.sum(Booking.rooms)).filter_by(guesthouse=guesthouse).filter(
        Booking.status != 'Rejected').filter(
        Booking.date_from <= date_to, Booking.date_to >= date_from).scalar() or 0
    limit = {'Boys': 10, 'Girls': 10, 'General': 5}.get(guesthouse, 5)
    return (limit - booked) >= rooms

def suggest_hotels():
    return [
        {"name": "Hotel Orange", "rating": 4.6, "price": "₹900", "distance": "0.5km", "link": "#"},
        {"name": "VNIT Residency", "rating": 4.4, "price": "₹850", "distance": "1.1km", "link": "#"},
        {"name": "SmartStay Hostel", "rating": 4.2, "price": "₹700", "distance": "1.8km", "link": "#"}
    ]