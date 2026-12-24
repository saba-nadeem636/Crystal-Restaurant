
from src.database import view_orders

orders = view_orders()

print("\n--- Crystal Restaurant Orders ---")

if orders:
    for order in orders:
        print(order)
else:
    print("No orders found yet.")
