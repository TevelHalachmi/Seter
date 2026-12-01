from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError
from extensions import auth_service
import re


class LoginForm(FlaskForm):
    email = StringField("Email", validators=[
        DataRequired(message="Please enter your email."),
        Email(message="Please enter a valid email."),
    ])
    password = PasswordField("Password", validators=[
        DataRequired(message="Please enter your password."),
    ])
    remember = BooleanField("Remember me")


class SignupForm(FlaskForm):
    email = StringField("Email", validators=[
        DataRequired(message="Please enter your email."),
        Email(message="Please enter a valid email."),
        Length(max=255),
    ])
    password = PasswordField("Password", validators=[
        DataRequired(message="Please choose a password."),
        Length(min=8, max=128, message="Password must be at least 8 characters."),
    ])
    confirm = PasswordField("Confirm password", validators=[
        DataRequired(message="Please repeat your password."),
        EqualTo("password", message="Passwords do not match."),
    ])
    accept_terms = BooleanField("I accept the Terms of Use and Privacy Policy", validators=[
        DataRequired(message="You must accept the terms to continue."),
    ])

    def validate_email(self, field):
        if auth_service.get_user_by_email(field.data.strip().lower()):
            raise ValidationError("This email is already registered.")

    def validate_password(self, field):
        password = field.data
        if not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password):
            raise ValidationError("Password must contain letters and digits.")