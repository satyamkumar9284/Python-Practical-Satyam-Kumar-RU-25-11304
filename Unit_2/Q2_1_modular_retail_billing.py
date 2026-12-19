# Name: Satyam Kumar
# Roll Number: RU-25-11304
# Unit: 2 | Question: 2.1
# Modular retail inventory and billing system.

from datetime import datetime
import math
from billing_utils import calculate_invoice

inventory = {
    "P101": {"name": "Notebook", "price": 80.0, "stock": 20, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 50.0, "stock": 30, "category": "Stationery"},
    "P103": {"name": "USB Drive", "price": 450.0, "stock": 10, "category": "Electronics"},
    "P104": {"name": "Mouse", "price": 600.0, "stock": 8, "category": "Electronics"}
}
promotional_categories = {"Stationery", "Books"}
cart = {}

print("=== RETAIL STORE ===")
for code, item in inventory.items():
    print(code, item["name"], f"Rs.{item['price']:.2f}", "Stock:", item["stock"])

while True:
    code = input("\nEnter product code (or DONE): ").strip().upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("Invalid product code.")
        continue
    try:
        qty = int(input("Quantity: "))
        if qty <= 0 or qty > inventory[code]["stock"]:
            raise ValueError
    except ValueError:
        print("Enter a valid quantity within available stock.")
        continue
    cart[code] = cart.get(code, 0) + qty
    inventory[code]["stock"] -= qty
    print("Added to cart.")

if not cart:
    print("Cart is empty.")
else:
    categories = {inventory[c]["category"] for c in cart}
    print("\nUnique purchased categories:", categories)
    print("Promotional category match:", categories & promotional_categories)
    subtotal, discount, gst, total = calculate_invoice(cart, inventory)
    print("\n========== INVOICE ==========")
    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    for code, qty in cart.items():
        item = inventory[code]
        print(f"{item['name']:<15} x {qty:<3} Rs.{item['price'] * qty:.2f}")
    print(f"Subtotal: Rs.{subtotal:.2f}")
    print(f"Discount: Rs.{discount:.2f}")
    print(f"GST (5%): Rs.{gst:.2f}")
    print(f"Grand Total: Rs.{total:.2f}")
    print("=============================")
