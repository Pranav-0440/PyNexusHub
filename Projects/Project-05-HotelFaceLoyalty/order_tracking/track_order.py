# order_tracking/track_order.py

import sqlite3
from datetime import datetime

DB_PATH = "database/guests.db"

def track_order(guest_id):
    print("\n🧾 Place a new order for the guest.")

    items = []
    total = 0

    while True:
        item = input("Enter item name (or 'done' to finish): ").strip()
        if item.lower() == "done":
            break

        try:
            price = float(input("Enter item price (₹): "))
            items.append((item, price))
            total += price
        except ValueError:
            print("⚠️ Invalid price. Try again.")

    if not items:
        print("❌ No items ordered.")
        return

    # Calculate loyalty discount
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT visits FROM guests WHERE id = ?", (guest_id,))
    result = cursor.fetchone()
    visits = result[0] if result else 0
    conn.close()

    # Dynamic loyalty discount logic
    if visits >= 10:
        discount_percent = 20
    elif visits >= 5:
        discount_percent = 10
    else:
        discount_percent = 0

    discount_amount = total * (discount_percent / 100)
    final_total = total - discount_amount

    # Store order in DB
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO orders (guest_id, order_date, items, total, discount, final_total)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        guest_id,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        ", ".join([f"{item} (₹{price})" for item, price in items]),
        total,
        discount_amount,
        final_total
    ))
    conn.commit()
    conn.close()

    print(f"\n✅ Order saved.")
    print(f"🧮 Total: ₹{total:.2f}")
    print(f"💸 Discount ({discount_percent}%): -₹{discount_amount:.2f}")
    print(f"🧾 Final Amount: ₹{final_total:.2f}")
