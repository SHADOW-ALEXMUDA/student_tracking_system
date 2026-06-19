from datetime import datetime

from extensions import db


class Student(db.Model):

    __tablename__ = "student"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    matric_number = db.Column(
        db.String(50),
        unique=True
    )

    department = db.Column(
        db.String(100)
    )

    faculty = db.Column(
        db.String(100)
    )

    level = db.Column(
        db.String(20)
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id")
    )

    supervisor_id = db.Column(
        db.Integer,
        db.ForeignKey("supervisor.id")
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )