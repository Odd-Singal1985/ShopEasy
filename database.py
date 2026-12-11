import os
import sqlite3
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shopeasy.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            mobile TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            price INTEGER NOT NULL,
            category TEXT NOT NULL,
            rating REAL NOT NULL,
            image_filename TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS cart (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL DEFAULT 1,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            full_name TEXT NOT NULL,
            address TEXT NOT NULL,
            mobile TEXT NOT NULL,
            total_amount INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            price INTEGER NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders (id),
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    """)

    # Seed 8 electronics products if table is empty
    cur.execute("SELECT COUNT(*) FROM products")
    if cur.fetchone()[0] == 0:
        products = [
            ("Wireless Earbuds", "Bluetooth 5.3 earbuds with active noise cancellation and 24h battery.", 1999, "Audio", 4.5, "earbuds.jpg"),
            ("Smart Watch", "AMOLED fitness watch with heart rate monitor and sleep tracking.", 3499, "Wearables", 4.6, "smartwatch.svg"),
            ("Bluetooth Speaker", "Portable 10W stereo speaker with deep bass and splash resistance.", 2299, "Audio", 4.4, "speaker.jpg"),
            ("Power Bank", "10000mAh fast-charging power bank with dual USB output ports.", 1299, "Accessories", 4.3, "powerbank.svg"),
            ("Laptop Bag", "Water-resistant 15.6-inch padded laptop backpack with USB port.", 1499, "Accessories", 4.5, "laptopbag.svg"),
            ("USB-C Charger", "30W PD fast wall adapter compatible with phones and tablets.", 899, "Accessories", 4.2, "charger.svg"),
            ("Mechanical Keyboard", "Compact tactile mechanical keyboard with white LED backlight.", 2999, "Accessories", 4.7, "keyboard.jpg"),
            ("Wireless Mouse", "Ergonomic 2.4GHz wireless mouse with silent clicks and 1600 DPI.", 799, "Accessories", 4.4, "mouse.jpg"),
        ]
        cur.executemany(
            "INSERT INTO products (name, description, price, category, rating, image_filename) VALUES (?, ?, ?, ?, ?, ?)",
            products,
        )

    # Seed a default demo user for testing and quick login
    cur.execute("SELECT COUNT(*) FROM users WHERE email = ?", ("student@shopeasy.com",))
    if cur.fetchone()[0] == 0:
        cur.execute(
            "INSERT INTO users (name, email, mobile, password_hash) VALUES (?, ?, ?, ?)",
            ("Rahul Sharma", "student@shopeasy.com", "9876543210", generate_password_hash("password123")),
        )

    conn.commit()
    conn.close()
