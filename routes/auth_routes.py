from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_login import (
    login_user,
    logout_user,
    current_user
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from extensions import db

from models.user import User


auth_bp = Blueprint(
    "auth",
    __name__
)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:

        return redirect(
            url_for(
                "student.dashboard"
            )
        )

    if request.method == "POST":

        username = request.form.get(
            "username"
        )

        email = request.form.get(
            "email"
        )

        password = request.form.get(
            "password"
        )

        user = User.query.filter_by(
            email=email
        ).first()

        if user:

            flash(
                "Email already exists.",
                "danger"
            )

            return redirect(
                url_for(
                    "auth.register"
                )
            )

        hashed_password = generate_password_hash(
            password
        )

        new_user = User(

            username=username,

            email=email,

            password=hashed_password
        )

        db.session.add(
            new_user
        )

        db.session.commit()

        flash(
            "Account created successfully.",
            "success"
        )

        return redirect(
            url_for(
                "auth.login"
            )
        )

    return render_template(
        "auth/register.html"
    )


@auth_bp.route("/", methods=["GET", "POST"])
@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:

        return redirect(
            url_for(
                "student.dashboard"
            )
        )

    if request.method == "POST":

        email = request.form.get(
            "email"
        )

        password = request.form.get(
            "password"
        )

        user = User.query.filter_by(
            email=email
        ).first()

        if user and check_password_hash(
            user.password,
            password
        ):

            login_user(
                user
            )

            return redirect(
                url_for(
                    "student.dashboard"
                )
            )

        flash(
            "Invalid email or password.",
            "danger"
        )

    return render_template(
        "auth/login.html"
    )


@auth_bp.route(
    "/forgot-password",
    methods=["GET", "POST"]
)
def forgot_password():

    if request.method == "POST":

        email = request.form.get(
            "email"
        )

        user = User.query.filter_by(
            email=email
        ).first()

        if user:

            return redirect(
                url_for(
                    "auth.reset_password",
                    user_id=user.id
                )
            )

        flash(
            "Email not found.",
            "danger"
        )

    return render_template(
        "auth/forgot_password.html"
    )


@auth_bp.route(
    "/reset-password/<int:user_id>",
    methods=["GET", "POST"]
)
def reset_password(user_id):

    user = User.query.get_or_404(
        user_id
    )

    if request.method == "POST":

        password = request.form.get(
            "password"
        )

        confirm_password = request.form.get(
            "confirm_password"
        )

        if password != confirm_password:

            flash(
                "Passwords do not match.",
                "danger"
            )

            return redirect(
                url_for(
                    "auth.reset_password",
                    user_id=user.id
                )
            )

        user.password = generate_password_hash(
            password
        )

        db.session.commit()

        flash(
            "Password changed successfully.",
            "success"
        )

        return redirect(
            url_for(
                "auth.login"
            )
        )

    return render_template(
        "auth/reset_password.html"
    )


@auth_bp.route("/logout")
def logout():

    logout_user()

    return redirect(
        url_for(
            "auth.login"
        )
    )