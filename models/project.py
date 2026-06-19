from datetime import datetime

from extensions import db


class Project(db.Model):

    __tablename__ = "project"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    status = db.Column(
        db.String(50),
        default="Ongoing"
    )

    progress = db.Column(
        db.Integer,
        default=0
    )

    category = db.Column(
        db.String(100),
        default="General"
    )

    milestone = db.Column(
        db.String(200)
    )

    comments = db.Column(
        db.Text
    )

    supervisor_name = db.Column(
        db.String(100)
    )

    file_name = db.Column(
        db.String(255)
    )

    deadline = db.Column(
        db.Date
    )

    activity_log = db.Column(
        db.Text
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

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )