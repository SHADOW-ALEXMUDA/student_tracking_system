from flask import (
    Blueprint,
    render_template
)

from flask_login import (
    login_required,
    current_user
)

from models.project import Project
from models.student import Student
from models.notification import Notification


student_bp = Blueprint(
    "student",
    __name__
)


@student_bp.route("/dashboard")
@login_required
def dashboard():

    total_projects = Project.query.filter_by(
        user_id=current_user.id
    ).count()

    ongoing_projects = Project.query.filter_by(
        user_id=current_user.id,
        status="Ongoing"
    ).count()

    completed_projects = Project.query.filter_by(
        user_id=current_user.id,
        status="Completed"
    ).count()

    latest_projects = Project.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Project.created_at.desc()
    ).limit(5).all()

    return render_template(
        "dashboard/student_dashboard.html",

        total_projects=total_projects,

        ongoing_projects=ongoing_projects,

        completed_projects=completed_projects,

        latest_projects=latest_projects
    )


@student_bp.route("/profile")
@login_required
def profile():

    student = Student.query.filter_by(
        user_id=current_user.id
    ).first()

    return render_template(
        "dashboard/profile.html",
        student=student
    )


@student_bp.route("/notifications")
@login_required
def notifications():

    notifications = [
        "Welcome to Student Tracking System",
        "Project updates will appear here",
        "Supervisor notifications will appear here"
    ]

    return render_template(
        "dashboard/notifications.html",
        notifications=notifications
    )