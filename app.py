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


secret_key = os.environ.get("AQUAFRESH_SECRET_KEY")
if not secret_key:
    raise RuntimeError("AQUAFRESH_SECRET_KEY is required")

app.secret_key = secret_key


orders = [
    {"id": 101, "customer": "Ali", "product": "19L Water Bottle", "status": "Delivered"},
    {"id": 102, "customer": "Sara", "product": "12L Water Bottle", "status": "Pending"},
    {"id": 103, "customer": "Ahmed", "product": "19L Water Bottle", "status": "Processing"}
]


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        stored_username = os.environ.get("AQUAFRESH_ADMIN_USERNAME")
        stored_password_hash = os.environ.get("AQUAFRESH_ADMIN_PASSWORD_HASH")

        if (
            stored_username
            and stored_password_hash
            and username == stored_username
            and check_password_hash(stored_password_hash, password)
        ):
            session.clear()
            session["logged_in"] = True
            session["role"] = "admin"
            return redirect("/orders")

        customer_accounts = {
            "ali": ("Ali", os.environ.get("AQUAFRESH_ALI_PASSWORD_HASH")),
            "sara": ("Sara", os.environ.get("AQUAFRESH_SARA_PASSWORD_HASH")),
            "ahmed": ("Ahmed", os.environ.get("AQUAFRESH_AHMED_PASSWORD_HASH")),
        }

        account = customer_accounts.get(username.lower())

        if account:
            customer_name, password_hash = account

            if password_hash and check_password_hash(password_hash, password):
                session.clear()
                session["logged_in"] = True
                session["role"] = "customer"
                session["customer"] = customer_name
                return redirect("/orders")

        return render_template("login.html", error="Invalid username or password")

    return render_template("login.html")


@app.route("/orders")
def home():
    if not session.get("logged_in"):
        return redirect("/")

    if session.get("role") == "admin":
        visible_orders = orders
    elif session.get("role") == "customer":
        visible_orders = [
            order for order in orders
            if order["customer"] == session.get("customer")
        ]
    else:
        return redirect("/")

    return render_template("orders.html", orders=visible_orders)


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

    if session.get("role") == "customer":
        if order["customer"] != session.get("customer"):
            return "Forbidden: You cannot access another customer's order", 403
    elif session.get("role") != "admin":
        return "Forbidden", 403

    return render_template("detail.html", order=order)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
