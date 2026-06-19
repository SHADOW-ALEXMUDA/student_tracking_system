import os

from flask import Flask

from config import Config

from extensions import (
    db,
    login_manager
)


# Models

from models.user import User
from models.student import Student
from models.supervisor import Supervisor
from models.project import Project
from models.notification import Notification


# Login loader

import models.auth_loader


# Blueprints

from routes.auth_routes import auth_bp
from routes.student_routes import student_bp
from routes.admin_routes import admin_bp
from routes.project_routes import project_bp
from routes.supervisor_routes import supervisor_bp


def create_app():

    app = Flask(__name__)

    app.config.from_object(
        Config
    )

    db.init_app(
        app
    )

    login_manager.init_app(
        app
    )

    # Ensure uploads folder exists

    os.makedirs(
        app.config["UPLOAD_FOLDER"],
        exist_ok=True
    )

    # Register blueprints

    app.register_blueprint(
        auth_bp,
        url_prefix="/auth"
    )

    app.register_blueprint(
        student_bp,
        url_prefix="/student"
    )

    app.register_blueprint(
        admin_bp,
        url_prefix="/admin"
    )

    app.register_blueprint(
        project_bp,
        url_prefix="/project"
    )

    app.register_blueprint(
        supervisor_bp,
        url_prefix="/supervisor"
    )

    return app


app = create_app()


if __name__ == "__main__":

    with app.app_context():

        db.create_all()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )