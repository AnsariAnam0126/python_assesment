# Corrected Code
items = []
prices = []

while True:
    item = input("Enter food item (or 'done' to finish): ")
    if item == "done":
        break
    try:
        price = float(input("Enter price: "))
        if price <= 0:
            print("Error: Price must be more than 0.")
            continue
        items.append(item)
        prices.append(price)
    except ValueError:
        print("Error: Please type numbers only for price.")

if len(items) == 0:
    print("You did not order any food item. Bill cancelled.")
else:
    try:
        prev_orders = int(input("How many previous orders? "))
        if prev_orders < 0:
            prev_orders = 0
    except ValueError:
        print("Wrong input, taking previous orders as 0.")
        prev_orders = 0

    subtotal = sum(prices)

    if prev_orders > 5:
        discount = subtotal * 0.10
    else:
        discount = 0


    after_discount = subtotal - discount
    gst = after_discount * 0.18
    delivery_fee = 30

    total = after_discount + gst + delivery_fee

    print("\n--- Final Receipt ---")
    for i in range(len(items)):
        print(items[i], ": Rs", prices[i])
    print("Subtotal:", subtotal)
    if discount > 0:
        print("Loyalty Discount (10%):", discount)
    print("GST (18%):", round(gst, 2))
    print("Delivery Fee:", delivery_fee)
    print("Final Amount Payable:", round(total, 2))