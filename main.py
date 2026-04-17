import re
from http import HTTPStatus

from flask import Flask, render_template, request

app = Flask(__name__)

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

# Demo credentials only — do NOT use real credentials in committed code.
ADMIN_EMAIL = "test@gmail.com"
ADMIN_PASSWORD = "admin"


@app.route("/")
def first():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def login():
    uname = request.form.get("uname", "").strip()
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")

    missing = [
        name
        for name, value in (("uname", uname), ("email", email), ("password", password))
        if not value
    ]
    if missing:
        return (
            {"error": "Missing required fields", "fields": missing},
            HTTPStatus.BAD_REQUEST,
        )

    if not EMAIL_PATTERN.match(email):
        return {"error": "Invalid email format"}, HTTPStatus.BAD_REQUEST

    if email == ADMIN_EMAIL and password == ADMIN_PASSWORD:
        return render_template("admin.html", data=email)

    return {"error": "Invalid credentials"}, HTTPStatus.UNAUTHORIZED


@app.errorhandler(HTTPStatus.NOT_FOUND)
def not_found(_error):
    return {"error": "Not found"}, HTTPStatus.NOT_FOUND


@app.errorhandler(HTTPStatus.METHOD_NOT_ALLOWED)
def method_not_allowed(_error):
    return {"error": "Method not allowed"}, HTTPStatus.METHOD_NOT_ALLOWED


@app.errorhandler(HTTPStatus.INTERNAL_SERVER_ERROR)
def internal_error(_error):
    return {"error": "Internal server error"}, HTTPStatus.INTERNAL_SERVER_ERROR


if __name__ == "__main__":
    # run() method of Flask class runs the application
    # on the local development server.
    app.run(debug=True)
