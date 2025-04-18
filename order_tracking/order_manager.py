import sqlite3

def create_order(guest_name, order_total):
    # Connect to the database
    conn = sqlite3.connect("database/guests.db")
    cursor = conn.cursor()
    
    # Fetch guest's data
    cursor.execute("SELECT * FROM guests WHERE name=?", (guest_name,))
    guest = cursor.fetchone()

    if guest:
        guest_id, name, visits, total_orders = guest
        # Add a new order
        cursor.execute("UPDATE guests SET total_orders=? WHERE name=?", (total_orders + 1, guest_name))
        print(f"[ORDER LOGGED] {guest_name} has placed a new order. Total Orders: {total_orders + 1}")
        
        # Check for discount eligibility
        if visits >= 3 and total_orders + 1 >= 5:
            discount = calculate_discount(order_total)
            print(f"[DISCOUNT ELIGIBLE] {guest_name} qualifies for a discount of ${discount:.2f}!")
            print(f"Discounted Total: ${order_total - discount:.2f}")
        else:
            print(f"[NO DISCOUNT] {guest_name} does not qualify for a discount yet.")
    else:
        print(f"[ERROR] Guest {guest_name} not found.")
    
    conn.commit()
    conn.close()

def calculate_discount(order_total):
    # Example discount logic: 10% off if eligible
    return order_total * 0.10

if __name__ == "__main__":
    guest_name = input("Enter guest name for order: ")
    order_total = float(input("Enter order total amount: $"))
    create_order(guest_name, order_total)
