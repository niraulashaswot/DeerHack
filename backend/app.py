
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

<<<<<<< HEAD
if __name__ == "__main__":
    print("Starting DeerHack...")
    app.run(debug=True)
=======
@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")
>>>>>>> 9635bf5d21e1ee8fbbd7fa59d7ae3474490f540f
