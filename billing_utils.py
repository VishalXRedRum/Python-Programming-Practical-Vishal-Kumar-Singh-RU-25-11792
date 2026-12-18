# Name: Vishal Kumar Singh Roll No: RU-25-11792 Unit: 2  Question: 2.1
# Helper functions for retail billing

def make_bill(cart, inventory, promotional_categories):
    total = 0
    purchased_categories = set()

    for code, quantity in cart:
        item = inventory[code]
        total += item["price"] * quantity
        purchased_categories.add(item["category"])
        item["stock"] -= quantity

    print("Unique categories:", purchased_categories)
    print("Promotional categories matched:", purchased_categories & promotional_categories)
    discount = total * 0.10 if total >= 1000 else total * 0.05 if total >= 500 else 0
    gst = (total - discount) * 0.05
    print(f"Subtotal: Rs.{total:.2f}")
    print(f"Discount: Rs.{discount:.2f}")
    print(f"GST: Rs.{gst:.2f}")
    print(f"Final bill: Rs.{total - discount + gst:.2f}")
