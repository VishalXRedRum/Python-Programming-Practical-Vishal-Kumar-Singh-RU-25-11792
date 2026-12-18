# Name: Vishal Kumar Singh  Roll No: RU-25-11792 Unit: 2  Question: 2.1
# Main retail inventory and billing program

import datetime
import billing_utils

inventory = {
    1: {"name": "Pen", "price": 10, "stock": 50, "category": "Stationery"},
    2: {"name": "Book", "price": 100, "stock": 20, "category": "Books"},
    3: {"name": "Bag", "price": 500, "stock": 10, "category": "Accessories"}
}
promotions = {"Books", "Accessories"}
cart = []

while True:
    print("\n1.Show items  2.Add to cart  3.Generate bill  4.Exit")
    choice = input("Choice: ")
    if choice == "1":
        for code, item in inventory.items():
            print(code, item)
    elif choice == "2":
        code = int(input("Item code: "))
        quantity = int(input("Quantity: "))
        if code in inventory and 0 < quantity <= inventory[code]["stock"]:
            cart.append((code, quantity))
            print("Added to cart")
        else:
            print("Invalid item or insufficient stock")
    elif choice == "3":
        print("Invoice time:", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        billing_utils.make_bill(cart, inventory, promotions)
        break
    elif choice == "4":
        break
    else:
        print("Invalid choice")
