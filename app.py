from flask import Flask, render_template, request
from markupsafe import escape

app = Flask(__name__)

@app.route("/")
def index():
    return "Flask Exercises 43-48"

@app.route("/ex43")
def ex43():
    return "Exercise 43: Flask Online"

@app.route("/ex44")
def ex44():
    return "Exercise 44: Hello Flask"

@app.route("/ex45/user/<username>")
def ex45(username):
    return f"Exercise 45: User {escape(username)}"

@app.route("/ex46/home")
def ex46_home():
    return render_template("home.html")

@app.route("/ex47/person")
def ex47_person():
    x = {
        "name": "John",
        "age": 30,
        "city": "New York"
    }
    return render_template("person.html", x=x)

@app.route("/ex48", methods=["GET", "POST"])
def ex48():
    result = None
    if request.method == "POST":
        x = int(request.form["x"])
        result = x * 2
    return render_template("double.html", result=result)

if __name__ == "__main__":
    app.run()