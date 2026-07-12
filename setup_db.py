"""
setup_db.py
Purpose: Create a local SQLite database with sample order data.
Run this ONCE to set up the database.
"""

import sqlite3

def create_database():
    conn = sqlite3.connect("orders.db")
    cursor = conn.cursor()

    # Create the orders table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            item TEXT NOT NULL,
            price REAL NOT NULL,
            days_since_purchase INTEGER NOT NULL,
            status TEXT NOT NULL
        )
    """)

    # Insert sample data (won't duplicate if already exists)
    sample_orders = [
        ("ORD123", "Headphones", 49.99, 5, "delivered"),
        ("ORD456", "Laptop", 1200.00, 45, "delivered"),
        ("ORD789", "Shoes", 79.99, 2, "damaged_in_transit"),
    ]

    cursor.executemany(
        "INSERT OR IGNORE INTO orders VALUES (?, ?, ?, ?, ?)",
        sample_orders
    )

    conn.commit()
    conn.close()
    print("✅ Database created successfully: orders.db")


if __name__ == "__main__":
    create_database()