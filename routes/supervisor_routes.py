from flask import (
    Blueprint,
    render_template
)

from flask_login import (
    login_required
)

from models.supervisor import Supervisor

supervisor_bp = Blueprint(
    "supervisor",
    __name__
)


@supervisor_bp.route("/dashboard")
@login_required
def dashboard():

    supervisors = Supervisor.query.all()

    return render_template(
        "dashboard/supervisor_dashboard.html",
        supervisors=supervisors
    )