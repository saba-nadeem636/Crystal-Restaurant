
import sqlite3
from pathlib import Path

# Database location
DB_PATH = Path(__file__).parent.parent / "data" / "crystal.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    # Orders table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            total_amount REAL,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Order items table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            food_name TEXT,
            quantity INTEGER,
            price REAL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        )
    """)

    # Table reservations
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reservations (
            reservation_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            phone TEXT,
            booking_date TEXT NOT NULL,
            booking_time TEXT NOT NULL,
            guests INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Add phone column if an older reservations table exists
    cursor.execute("PRAGMA table_info(reservations)")
    columns = [column[1] for column in cursor.fetchall()]

    if "phone" not in columns:
        cursor.execute(
            "ALTER TABLE reservations ADD COLUMN phone TEXT"
        )

    connection.commit()
    connection.close()

    print("Crystal Restaurant Database Created Successfully!")


def view_orders():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM orders")
    orders = cursor.fetchall()

    connection.close()
    return orders


def view_reservations():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM reservations")
    reservations = cursor.fetchall()

    connection.close()
    return reservations


if __name__ == "__main__":
    create_tables()
