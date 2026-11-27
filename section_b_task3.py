# Task 3: Order History File Logger
import json

def add_new_order():
    name = input("Enter customer name: ")
    items_text = input("Enter food items (separated by comma): ")
    items_list = items_text.split(",")

    try:
        amount = float(input("Enter total amount (Rs): "))
    except ValueError:
        print("Error: Please enter a valid number for amount.")
        return

    status = input("Enter order status (Pending/Delivered): ")


    try:
        file = open("orders.json", "r")
        all_orders = json.load(file)
        file.close()
    except FileNotFoundError:
        all_orders = []

    new_order = {
        "customer_name": name,
        "items": items_list,
        "total_amount": amount,
        "status": status
    }

    all_orders.append(new_order)

    # Save updated orders back to file
    file = open("orders.json", "w")
    json.dump(all_orders, file, indent=4)
    file.close()
    print("Order saved successfully!")

def view_all_orders():
    try:
        file = open("orders.json", "r")
        all_orders = json.load(file)
        file.close()

        print("\n--- Past Orders ---")
        for order in all_orders:
            print("Customer:", order["customer_name"], "| Items:", order["items"], "| Total: Rs", order["total_amount"], "| Status:", order["status"])
    except FileNotFoundError:
        print("No order history found yet.")

while True:
    print("\n1. Add New Order")
    print("2. View Orders")
    print("3. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        add_new_order()
    elif choice == "2":
        view_all_orders()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid option.")