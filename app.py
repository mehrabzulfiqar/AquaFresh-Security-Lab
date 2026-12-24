from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "aquafresh-demo-secret-key"

orders = [
    {"id": 101, "customer": "Ali", "product": "19L Water Bottle", "status": "Delivered"},
    {"id": 102, "customer": "Sara", "product": "12L Water Bottle", "status": "Pending"},
    {"id": 103, "customer": "Ahmed", "product": "19L Water Bottle", "status": "Processing"}
]

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "demo123":
            session["logged_in"] = True
            return redirect("/orders")

        return render_template("login.html", error="Invalid username or password")

    return render_template("login.html")


@app.route("/orders")
def home():
    if not session.get("logged_in"):
        return redirect("/")

    return render_template("index.html", orders=orders)


@app.route("/order/<int:order_id>")
def order_detail(order_id):
    if not session.get("logged_in"):
        return redirect("/")

    order = next((o for o in orders if o["id"] == order_id), None)

    if order is None:
        return "Order not found", 404

    return render_template("detail.html", order=order)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
