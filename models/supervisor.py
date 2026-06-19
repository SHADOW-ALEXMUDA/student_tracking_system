from extensions import db


class Supervisor(db.Model):

    __tablename__ = "supervisor"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    full_name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True
    )

    department = db.Column(
        db.String(100)
    )

    phone = db.Column(
        db.String(30)
    )

    office = db.Column(
        db.String(100)
    )

    students = db.relationship(
        "Student",
        backref="supervisor",
        lazy=True
    )