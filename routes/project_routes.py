import os

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    current_app,
    send_from_directory
)

from flask_login import (
    login_required,
    current_user
)

from werkzeug.utils import secure_filename

from extensions import db
from models.project import Project


project_bp = Blueprint(
    "project",
    __name__
)


@project_bp.route("/list")
@login_required
def project_list():

    projects = Project.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "project/project_list.html",
        projects=projects
    )


@project_bp.route(
    "/create",
    methods=["GET", "POST"]
)
@login_required
def create_project():

    if request.method == "POST":

        filename = None

        uploaded_file = request.files.get(
            "file"
        )

        if uploaded_file and uploaded_file.filename != "":

            filename = secure_filename(
                uploaded_file.filename
            )

            os.makedirs(
                current_app.config["UPLOAD_FOLDER"],
                exist_ok=True
            )

            uploaded_file.save(
                os.path.join(
                    current_app.config["UPLOAD_FOLDER"],
                    filename
                )
            )

        project = Project(

            title=request.form.get(
                "title"
            ),

            description=request.form.get(
                "description"
            ),

            category=request.form.get(
                "category"
            ),

            milestone=request.form.get(
                "milestone"
            ),

            supervisor_name=request.form.get(
                "supervisor_name"
            ),

            comments=request.form.get(
                "comments"
            ),

            activity_log=request.form.get(
                "activity_log"
            ),

            progress=int(
                request.form.get(
                    "progress",
                    0
                )
            ),

            file_name=filename,

            user_id=current_user.id
        )

        db.session.add(
            project
        )

        db.session.commit()

        return redirect(
            url_for(
                "project.project_list"
            )
        )

    return render_template(
        "project/create_project.html"
    )


@project_bp.route(
    "/detail/<int:project_id>"
)
@login_required
def project_detail(project_id):

    project = Project.query.get_or_404(
        project_id
    )

    return render_template(
        "project/project_detail.html",
        project=project
    )


@project_bp.route(
    "/edit/<int:project_id>",
    methods=["GET", "POST"]
)
@login_required
def edit_project(project_id):

    project = Project.query.get_or_404(
        project_id
    )

    if request.method == "POST":

        project.title = request.form.get(
            "title"
        )

        project.description = request.form.get(
            "description"
        )

        project.status = request.form.get(
            "status"
        )

        project.progress = int(
            request.form.get(
                "progress"
            )
        )

        project.category = request.form.get(
            "category"
        )

        project.milestone = request.form.get(
            "milestone"
        )

        project.supervisor_name = request.form.get(
            "supervisor_name"
        )

        project.comments = request.form.get(
            "comments"
        )

        project.activity_log = request.form.get(
            "activity_log"
        )

        db.session.commit()

        return redirect(
            url_for(
                "project.project_detail",
                project_id=project.id
            )
        )

    return render_template(
        "project/edit_project.html",
        project=project
    )


@project_bp.route(
    "/delete/<int:project_id>"
)
@login_required
def delete_project(project_id):

    project = Project.query.get_or_404(
        project_id
    )

    db.session.delete(
        project
    )

    db.session.commit()

    return redirect(
        url_for(
            "project.project_list"
        )
    )


@project_bp.route(
    "/download/<filename>"
)
@login_required
def download_file(filename):

    return send_from_directory(
        current_app.config[
            "UPLOAD_FOLDER"
        ],
        filename,
        as_attachment=True
    )