from datetime import datetime, date
from . import db
from flask_login import UserMixin


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


    applications = db.relationship("Application", backref="user", lazy="dynamic", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User {self.email}>"

class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False, index=True)

    company = db.Column(db.String(200), nullable=False)
    role_title = db.Column(db.String(200), nullable=False)

    status = db.Column(db.String(30), nullable=False, default="Applied")

    date_applied = db.Column(db.Date, nullable=False, default=date.today)

    source = db.Column(db.String(50), nullable=True)
    job_url = db.Column(db.String(500), nullable=True)

    salary = db.Column(db.String(50), nullable=True)
    location = db.Column(db.String(150), nullable=True)

    contact_name = db.Column(db.String(150), nullable=True)
    contact_email = db.Column(db.String(255), nullable=True)
    contact_number = db.Column(db.String(255), nullable=True)

    notes = db.Column(db.Text, nullable=True)
    feedback = db.Column(db.Text, nullable=True)

    follow_up_date = db.Column(db.Date, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<Application {self.company} - {self.role_title}>"