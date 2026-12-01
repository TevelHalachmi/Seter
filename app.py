from flask import Flask, render_template
from auth.routes import bp as auth_bp  
from extensions import csrf, login_manager, auth_service
from services.db_service import DBService
import os


def create_app():
    app = Flask(__name__)
    
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-key")
    
    app.register_blueprint(auth_bp)
    
    csrf.init_app(app)
    
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    
    auth_service.init_service(
        DBService(app, os.environ.get("USERS_DB_SCHEMA_PATH"), os.environ.get("USERS_DB_PATH")),
        login_manager)
    
    return app


app = create_app()


@app.route("/", methods=["GET", "POST"])
def home():
    return "Seter"


if __name__ == "__main__":
    app.run(debug=True)    