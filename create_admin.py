from werkzeug.security import (
    generate_password_hash
)

from run import app

from extensions import db

from models.user import User


with app.app_context():

    admin = User.query.filter_by(
        email="admin@gmail.com"
    ).first()

    if admin:

        print(
            "Admin already exists."
        )

    else:

        admin = User(

            username="Admin",

            email="admin@gmail.com",

            password=generate_password_hash(
                "admin123"
            ),

            role="admin"
        )

        db.session.add(
            admin
        )

        db.session.commit()

        print(
            "Admin created successfully."
        )