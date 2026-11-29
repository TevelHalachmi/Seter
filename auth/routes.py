from flask import Blueprint, render_template, request, jsonify
from flask_wtf.csrf import CSRFError
from auth.forms import LoginForm, SignupForm

bp = Blueprint("auth", __name__, url_prefix="/auth")


def wants_json():
    return request.headers.get("X-Requested-With") == "XMLHttpRequest"


@bp.app_errorhandler(CSRFError)
def csrf_error(error):
    if wants_json():
        return jsonify(ok=False, errors={"csrf_token": [error.description]}), 400
    return error


def handle_form(form, template):
    if form.validate_on_submit():
        if wants_json():
            return jsonify(ok=True, redirect=request.path)
        return render_template(template, form=form)

    if request.method == "POST" and wants_json():
        return jsonify(ok=False, errors=form.errors), 400

    return render_template(template, form=form)


@bp.route("/login", methods=["GET", "POST"])
def login():
    return handle_form(LoginForm(), "auth/login.html")


@bp.route("/signup", methods=["GET", "POST"])
def signup():
    return handle_form(SignupForm(), "auth/signup.html")
