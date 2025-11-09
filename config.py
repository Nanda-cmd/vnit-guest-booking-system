class Config:
    SECRET_KEY = 'hackathon!'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///guesthouse.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USERNAME = 'your-email@gmail.com'  # <-- change to working email
    MAIL_PASSWORD = 'your-app-password'      # use Gmail App Password for 2FA!
    MAIL_USE_TLS = True
    MAIL_USE_SSL = False