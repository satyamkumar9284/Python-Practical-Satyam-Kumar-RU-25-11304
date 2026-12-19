# Name: Satyam Kumar | Roll Number: RU-25-11304
# Unit: 2 | Helper module for Question 2.1

def calculate_discount(amount):
    if amount >= 5000:
        return amount * 0.10
    if amount >= 2000:
        return amount * 0.05
    return 0

def calculate_invoice(cart, inventory):
    subtotal = sum(inventory[code]["price"] * qty for code, qty in cart.items())
    discount = calculate_discount(subtotal)
    taxable = subtotal - discount
    gst = taxable * 0.05
    return subtotal, discount, gst, taxable + gst
