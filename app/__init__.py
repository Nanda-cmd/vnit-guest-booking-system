from flask import Flask, render_template
from .extensions import db, login_manager
from .models import User, Room


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    from .routes.student import student_bp
    from .routes.auth import auth_bp
    from .routes.faculty import faculty_bp
    from .routes.admin import admin_bp

    app.register_blueprint(student_bp, url_prefix='/student')
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(faculty_bp, url_prefix='/faculty')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    @app.route('/')
    def home():
        return render_template('index.html')

    with app.app_context():
        db.create_all()
        # Room initialization
        ROOMS = [
            ('G1', True,  'G', 1), ('G2', False, 'G', 2), ('G3', False, 'G', 3),
            ('G4', True,  'G', 4), ('G5', False, 'G', 5), ('F1', False, 'F', 1),
            ('F2', False, 'F', 2), ('F3', True,  'F', 3), ('F4', False, 'F', 4),
            ('F5', True,  'F', 5)
        ]
        for code, is_ac, floor, number in ROOMS:
            if not Room.query.filter_by(code=code).first():
                db.session.add(Room(code=code, is_ac=is_ac, floor=floor, number=number))
        db.session.commit()

        # Admin user auto-creation
        from werkzeug.security import generate_password_hash
        if not User.query.filter_by(username='admin').first():
            admin_user = User(
                username='admin',
                password=generate_password_hash('admin'),
                role='admin',
                name='Administrator'
            )
            db.session.add(admin_user)
            db.session.commit()

    @app.route('/accommodation')
    def accommodation():
        return render_template('Accomodation.html')

    @app.route('/hotel_suggestions')
    def hotel_suggestions():
        return render_template('hotel_suggestions.html')
    
    @app.route('/faqs')
    def faqs():
        return render_template('faqs.html')
    
    @app.route('/contactus')
    def contactus():
        return render_template('contactus.html')
    
    @app.route('/feedback')
    def feedback():
        return render_template('feedback.html')
    
    




    return app
