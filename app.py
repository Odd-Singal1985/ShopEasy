
import re
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db, init_db

app = Flask(__name__)
app.secret_key = "shopeasy_college_practical_secret_key"

# Ensure database and seed data exist on startup
init_db()


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated


def get_cart_count(user_id):
    conn = get_db()
    row = conn.execute(
        "SELECT COALESCE(SUM(quantity), 0) AS total FROM cart WHERE user_id = ?",
        (user_id,),
    ).fetchone()
    conn.close()
    return row["total"] if row else 0


@app.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("products"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if "user_id" in session:
        return redirect(url_for("products"))

    errors = {}
    form_data = {"name": "", "email": "", "mobile": ""}

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        mobile = request.form.get("mobile", "").strip()
        password = request.form.get("password", "")

        form_data = {"name": name, "email": email, "mobile": mobile}

        if not name:
            errors["name"] = "Name is required."
        if not email or not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
            errors["email"] = "Enter a valid email address."
        if not mobile or not re.match(r"^\d{10}$", mobile):
            errors["mobile"] = "Enter a valid 10-digit mobile number."
        if len(password) < 6:
            errors["password"] = "Password must be at least 6 characters."

        if not errors:
            conn = get_db()
            existing = conn.execute(
                "SELECT id FROM users WHERE email = ?", (email,)
            ).fetchone()

            if existing:
                errors["email"] = "Email is already registered."
                conn.close()
            else:
                conn.execute(
                    "INSERT INTO users (name, email, mobile, password_hash) VALUES (?, ?, ?, ?)",
                    (name, email, mobile, generate_password_hash(password)),
                )
                conn.commit()
                conn.close()
                return redirect(url_for("login", registered="1"))

    return render_template("register.html", errors=errors, form_data=form_data)


@app.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect(url_for("products"))

    error = None
    success_msg = None

    if request.args.get("registered") == "1":
        success_msg = "Registration successful. Please log in."

    email = ""

    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not email or not password:
            error = "Email and password are required."
        else:
            conn = get_db()
            user = conn.execute(
                "SELECT * FROM users WHERE email = ?", (email,)
            ).fetchone()
            conn.close()

            if user and check_password_hash(user["password_hash"], password):
                session["user_id"] = user["id"]
                session["user_name"] = user["name"]
                return redirect(url_for("products"))
            else:
                error = "Invalid email or password."

    return render_template(
        "login.html",
        error=error,
        success_msg=success_msg,
        email=email
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/products")
@login_required
def products():
    query = request.args.get("q", "").strip()
    category = request.args.get("category", "All").strip()

    conn = get_db()
    sql = "SELECT * FROM products WHERE 1=1"
    params = []

    if category and category != "All":
        sql += " AND category = ?"
        params.append(category)

    if query:
        sql += " AND LOWER(name) LIKE ?"
        params.append(f"%{query.lower()}%")

    items = conn.execute(sql, params).fetchall()
    conn.close()

    cart_count = get_cart_count(session["user_id"])

    return render_template(
        "products.html",
        products=items,
        search_query=query,
        selected_category=category,
        cart_count=cart_count,
    )


@app.route("/cart")
@login_required
def cart():
    user_id = session["user_id"]

    conn = get_db()
    items = conn.execute("""
        SELECT c.id AS cart_id, c.quantity, p.id AS product_id,
               p.name, p.price, p.image_filename
        FROM cart c
        JOIN products p ON c.product_id = p.id
        WHERE c.user_id = ?
    """, (user_id,)).fetchall()
    conn.close()

    subtotal = sum(item["price"] * item["quantity"] for item in items)
    delivery_charge = 49 if subtotal > 0 else 0
    total = subtotal + delivery_charge
    cart_count = sum(item["quantity"] for item in items)

    return render_template(
        "cart.html",
        items=items,
        subtotal=subtotal,
        delivery_charge=delivery_charge,
        total=total,
        cart_count=cart_count,
    )


@app.route("/cart/add", methods=["POST"])
@login_required
def add_to_cart():
    user_id = session["user_id"]
    data = request.get_json(silent=True) or request.form
    product_id = data.get("product_id")

    if not product_id:
        return jsonify({
            "status": "error",
            "message": "Product ID required"
        }), 400

    conn = get_db()

    existing = conn.execute(
        "SELECT id, quantity FROM cart WHERE user_id = ? AND product_id = ?",
        (user_id, product_id),
    ).fetchone()

    if existing:
        conn.execute(
            "UPDATE cart SET quantity = quantity + 1 WHERE id = ?",
            (existing["id"],),
        )
    else:
        conn.execute(
            "INSERT INTO cart (user_id, product_id, quantity) VALUES (?, ?, 1)",
            (user_id, product_id),
        )

    conn.commit()
    conn.close()

    cart_count = get_cart_count(user_id)

    if request.is_json:
        return jsonify({
            "status": "ok",
            "cart_count": cart_count
        })

    return redirect(url_for("products"))


@app.route("/cart/update", methods=["POST"])
@login_required
def update_cart():
    user_id = session["user_id"]
    cart_id = request.form.get("cart_id")
    action = request.form.get("action")

    conn = get_db()

    item = conn.execute(
        "SELECT id, quantity FROM cart WHERE id = ? AND user_id = ?",
        (cart_id, user_id),
    ).fetchone()

    if item:
        if action == "increase":
            conn.execute(
                "UPDATE cart SET quantity = quantity + 1 WHERE id = ?",
                (cart_id,)
            )

        elif action == "decrease":
            if item["quantity"] <= 1:
                conn.execute(
                    "DELETE FROM cart WHERE id = ? AND user_id = ?",
                    (cart_id, user_id)
                )
            else:
                conn.execute(
                    "UPDATE cart SET quantity = quantity - 1 WHERE id = ?",
                    (cart_id,)
                )

        conn.commit()

    conn.close()
    return redirect(url_for("cart"))


@app.route("/cart/remove/<int:cart_id>", methods=["POST"])
@login_required
def remove_from_cart(cart_id):
    user_id = session["user_id"]
    conn = get_db()

    try:
        cursor = conn.execute(
            "DELETE FROM cart WHERE id = ? AND user_id = ?",
            (cart_id, user_id)
        )

        conn.commit()

        print("REMOVE CART ID:", cart_id)
        print("USER ID:", user_id)
        print("ROWS DELETED:", cursor.rowcount)

    except Exception as error:
        conn.rollback()
        print("REMOVE CART ERROR:", error)

    finally:
        conn.close()

    return redirect(url_for("cart"))


@app.route("/checkout", methods=["GET", "POST"])
@login_required
def checkout():
    user_id = session["user_id"]
    conn = get_db()

    items = conn.execute("""
        SELECT c.quantity, p.id AS product_id, p.name, p.price
        FROM cart c
        JOIN products p ON c.product_id = p.id
        WHERE c.user_id = ?
    """, (user_id,)).fetchall()

    if not items:
        conn.close()
        return redirect(url_for("cart"))

    subtotal = sum(item["price"] * item["quantity"] for item in items)
    delivery_charge = 49
    total = subtotal + delivery_charge
    cart_count = sum(item["quantity"] for item in items)

    errors = {}
    form_data = {
        "full_name": session.get("user_name", ""),
        "address": "",
        "mobile": ""
    }

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        address = request.form.get("address", "").strip()
        mobile = request.form.get("mobile", "").strip()

        form_data = {
            "full_name": full_name,
            "address": address,
            "mobile": mobile
        }

        if not full_name:
            errors["full_name"] = "Full name is required."

        if not address:
            errors["address"] = "Delivery address is required."

        if not mobile or not re.match(r"^\d{10}$", mobile):
            errors["mobile"] = "Enter a valid 10-digit mobile number."

        if not errors:
            cur = conn.cursor()

            cur.execute(
                "INSERT INTO orders (user_id, full_name, address, mobile, total_amount) VALUES (?, ?, ?, ?, ?)",
                (user_id, full_name, address, mobile, total),
            )

            order_id = cur.lastrowid

            for item in items:
                cur.execute(
                    "INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)",
                    (
                        order_id,
                        item["product_id"],
                        item["quantity"],
                        item["price"]
                    ),
                )

            cur.execute(
                "DELETE FROM cart WHERE user_id = ?",
                (user_id,)
            )

            conn.commit()
            conn.close()

            return redirect(url_for("order_success", order_id=order_id))

    conn.close()

    return render_template(
        "checkout.html",
        items=items,
        subtotal=subtotal,
        delivery_charge=delivery_charge,
        total=total,
        cart_count=cart_count,
        errors=errors,
        form_data=form_data,
    )


@app.route("/order-success/<int:order_id>")
@login_required
def order_success(order_id):
    user_id = session["user_id"]

    conn = get_db()

    order = conn.execute(
        "SELECT * FROM orders WHERE id = ? AND user_id = ?",
        (order_id, user_id),
    ).fetchone()

    if not order:
        conn.close()
        return redirect(url_for("products"))

    order_items = conn.execute("""
        SELECT oi.quantity, oi.price, p.name
        FROM order_items oi
        JOIN products p ON oi.product_id = p.id
        WHERE oi.order_id = ?
    """, (order_id,)).fetchall()

    conn.close()

    return render_template(
        "order_success.html",
        order=order,
        order_items=order_items,
        cart_count=0,
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
