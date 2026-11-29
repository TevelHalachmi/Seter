from flask import Flask, render_template
from auth.routes import bp as auth_bp  


def create_app():
    app = Flask(__name__)
    
    app.register_blueprint(auth_bp)
    
    return app


app = create_app()


@app.route("/", methods=["GET", "POST"])
def home():
    return "Seter"


if __name__ == "__main__":
    app.run(debug=True)    