from flask import (
    Blueprint,
    render_template
)

from flask_login import (
    login_required
)

from models.user import User
from models.student import Student
from models.supervisor import Supervisor
from models.project import Project
from models.notification import Notification


admin_bp = Blueprint(
    "admin",
    __name__
)


@admin_bp.route("/dashboard")
@login_required
def dashboard():

    total_users = User.query.count()

    total_students = Student.query.count()

    total_supervisors = Supervisor.query.count()

    total_projects = Project.query.count()

    completed_projects = Project.query.filter_by(
        status="Completed"
    ).count()

    ongoing_projects = Project.query.filter_by(
        status="Ongoing"
    ).count()

    pending_projects = Project.query.filter_by(
        status="Pending"
    ).count()

    total_notifications = Notification.query.count()

    latest_projects = Project.query.order_by(
        Project.created_at.desc()
    ).limit(10).all()

    return render_template(
        "dashboard/admin_dashboard.html",

        total_users=total_users,

        total_students=total_students,

        total_supervisors=total_supervisors,

        total_projects=total_projects,

        completed_projects=completed_projects,

        ongoing_projects=ongoing_projects,

        pending_projects=pending_projects,

        total_notifications=total_notifications,

        latest_projects=latest_projects
    )


@admin_bp.route("/manage-users")
@login_required
def manage_users():

    users = User.query.all()

    return render_template(
        "dashboard/manage_users.html",
        users=users
    )


@admin_bp.route("/assign-supervisor")
@login_required
def assign_supervisor():

    students = Student.query.all()

    supervisors = Supervisor.query.all()

    return render_template(
        "dashboard/assign_supervisor.html",

        students=students,

        supervisors=supervisors
    )


@admin_bp.route("/statistics")
@login_required
def statistics():

    completed = Project.query.filter_by(
        status="Completed"
    ).count()

    ongoing = Project.query.filter_by(
        status="Ongoing"
    ).count()

    pending = Project.query.filter_by(
        status="Pending"
    ).count()

    return render_template(
        "dashboard/statistics.html",

        completed=completed,

        ongoing=ongoing,

        pending=pending
    )


@admin_bp.route("/reports")
@login_required
def reports():

    projects = Project.query.order_by(
        Project.created_at.desc()
    ).all()

    return render_template(
        "dashboard/reports.html",
        projects=projects
    )


@admin_bp.route("/activity-history")
@login_required
def activity_history():

    projects = Project.query.order_by(
        Project.updated_at.desc()
    ).all()

    return render_template(
        "dashboard/activity_history.html",
        projects=projects
    )


@admin_bp.route("/announcements")
@login_required
def announcements():

    notifications = Notification.query.order_by(
        Notification.created_at.desc()
    ).all()

    return render_template(
        "dashboard/announcements.html",
        notifications=notifications
    )


@admin_bp.route("/system-summary")
@login_required
def system_summary():

    return render_template(
        "dashboard/system_summary.html",

        users=User.query.count(),

        students=Student.query.count(),

        supervisors=Supervisor.query.count(),

        projects=Project.query.count(),

        notifications=Notification.query.count()
    )


@admin_bp.route("/charts")
@login_required
def charts():

    completed = Project.query.filter_by(
        status="Completed"
    ).count()

    ongoing = Project.query.filter_by(
        status="Ongoing"
    ).count()

    pending = Project.query.filter_by(
        status="Pending"
    ).count()

    return render_template(
        "dashboard/chart_dashboard.html",

        completed=completed,

        ongoing=ongoing,

        pending=pending
    )


@admin_bp.route("/final-report")
@login_required
def final_report():

    projects = Project.query.all()

    return render_template(
        "dashboard/final_report.html",
        projects=projects
    )


@admin_bp.route("/recent-notifications")
@login_required
def recent_notifications():

    notifications = Notification.query.order_by(
        Notification.created_at.desc()
    ).limit(10).all()

    return render_template(
        "dashboard/recent_notifications.html",
        notifications=notifications
    )


@admin_bp.route("/analytics-dashboard")
@login_required
def analytics_dashboard():

    completed = Project.query.filter_by(
        status="Completed"
    ).count()

    ongoing = Project.query.filter_by(
        status="Ongoing"
    ).count()

    pending = Project.query.filter_by(
        status="Pending"
    ).count()

    total_projects = Project.query.count()

    return render_template(
        "dashboard/analytics_dashboard.html",

        completed=completed,

        ongoing=ongoing,

        pending=pending,

        total_projects=total_projects
    )


@admin_bp.route("/settings")
@login_required
def settings():

    return render_template(
        "dashboard/settings.html"
    )


@admin_bp.route("/export-data")
@login_required
def export_data():

    projects = Project.query.all()

    return render_template(
        "dashboard/export_data.html",
        projects=projects
    )


@admin_bp.route("/system-health")
@login_required
def system_health():

    return render_template(
        "dashboard/system_health.html"
    )


@admin_bp.route("/recent-logs")
@login_required
def recent_logs():

    projects = Project.query.order_by(
        Project.updated_at.desc()
    ).limit(20).all()

    return render_template(
        "dashboard/recent_logs.html",
        projects=projects
    )


@admin_bp.route("/widgets")
@login_required
def widgets():

    return render_template(
        "dashboard/widgets.html"
    )