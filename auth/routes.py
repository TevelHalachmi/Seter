from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash
from flask_wtf.csrf import CSRFError
from flask_login import login_user, logout_user
from auth.forms import LoginForm, SignupForm
from extensions import auth_service

bp = Blueprint("auth", __name__, url_prefix="/auth")


def wants_json():
    return request.headers.get("X-Requested-With") == "fetch"

@bp.app_errorhandler(CSRFError)
def csrf_error(error):
    if wants_json():
        return jsonify(ok=False, errors={"csrf_token": [error.description]}), 400
    return error

def reply(form, template, errors=None, redirect_to=None):
    if redirect_to:
        if wants_json():
            return jsonify(ok=True, redirect=redirect_to)
        return redirect(redirect_to)

    if errors is None and form.is_submitted():
        errors = form.errors

    if errors:
        if wants_json():
            return jsonify(ok=False, errors=errors), 400
        for message in errors.get("form", []):
            flash(message, "error")

    return render_template(template, form=form)

@bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        user = auth_service.authenticate(form.email.data, form.password.data)
        if user is None:
            return reply(form, "auth/login.html",
                         errors={"form": ["Invalid email or password."]})
        login_user(user, remember=form.remember.data)
        return reply(form, "auth/login.html", redirect_to=url_for("home"))

    return reply(form, "auth/login.html")

@bp.route("/signup", methods=["GET", "POST"])
def signup():
    form = SignupForm()

    if form.validate_on_submit():
        user_id = auth_service.create_user(form.email.data, form.password.data)
        if user_id is None:
            return reply(form, "auth/signup.html",
                         errors={"email": ["This email is already registered."]})
        flash("Account created. You can log in now.", "success")
        return reply(form, "auth/signup.html", redirect_to=url_for("auth.login"))

    return reply(form, "auth/signup.html")

@bp.route("/logout", methods=["POST"])
def logout():
    logout_user()
    return redirect(url_for("auth.login"))