from flask import Flask

app = Flask("Seter")

@app.route("/")
def home():
    return "Seter"

if __name__ == "__main__":
    app.run(debug=True)    