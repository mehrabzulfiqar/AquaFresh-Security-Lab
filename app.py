import os
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import check_password_hash


app = Flask(__name__)
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
)
@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Content-Security-Policy"] = "default-src 'self'; frame-ancestors 'none'"
    return response
# Secure secret key from environment variable
secret_key = os.environ.get("AQUAFRESH_SECRET_KEY")

if not secret_key:
    raise RuntimeError("AQUAFRESH_SECRET_KEY is required")

app.secret_key = secret_key

# Demo orders
orders = [
    {"id": 101, "customer": "Ali", "product": "19L Water Bottle", "status": "Delivered"},
    {"id": 102, "customer": "Sara", "product": "12L Water Bottle", "status": "Pending"},
    {"id": 103, "customer": "Ahmed", "product": "19L Water Bottle", "status": "Processing"}
]


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        stored_username = os.environ.get("AQUAFRESH_ADMIN_USERNAME")
        stored_password_hash = os.environ.get("AQUAFRESH_ADMIN_PASSWORD_HASH")

        if (
            stored_username
            and stored_password_hash
            and username == stored_username
            and check_password_hash(stored_password_hash, password)
        ):
            session["logged_in"] = True
            return redirect("/orders")

        return render_template(
            "login.html",
            error="Invalid username or password"
        )

    return render_template("login.html")


@app.route("/orders")
def home():
    if not session.get("logged_in"):
        return redirect("/")

    return render_template("orders.html", orders=orders)


@app.route("/order/<int:order_id>")
def order_detail(order_id):
    if not session.get("logged_in"):
        return redirect("/")

    order = next(
        (o for o in orders if o["id"] == order_id),
        None
    )

    if order is None:
        return "Order not found", 404

    return render_template("detail.html", order=order)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
