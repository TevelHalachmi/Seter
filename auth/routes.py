from flask import Blueprint, render_template
from auth.forms import LoginForm, SignupForm

bp = Blueprint("auth", __name__, url_prefix="/auth")

@bp.route("/login", methods=["GET", "POST"])
def login():
    return render_template("auth/login.html", form=LoginForm())
    

@bp.route("/signup", methods=["GET", "POST"])
def signup():
    return render_template("auth/signup.html", form=SignupForm())
