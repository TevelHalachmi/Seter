from flask import Flask, render_template
from auth.routes import bp as auth_bp  
from extensions import csrf
import os


def create_app():
    app = Flask(__name__)
    
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-key")
    
    app.register_blueprint(auth_bp)
    
    csrf.init_app(app)
    
    return app


app = create_app()


@app.route("/", methods=["GET", "POST"])
def home():
    return "Seter"


if __name__ == "__main__":
    app.run(debug=True)    