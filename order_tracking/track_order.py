# order_tracking/track_order.py

import csv
import os
from datetime import datetime

ORDER_CSV = os.path.join("order_tracking", "orders.csv")

def track_order(guest_id):
    order_item = input("Enter order item: ")
    order_amount = input("Enter amount: ")

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(ORDER_CSV, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([guest_id, order_item, order_amount, now])
    
    print("Order recorded successfully.")
