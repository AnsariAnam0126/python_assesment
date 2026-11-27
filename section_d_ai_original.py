# AI Generated Original Code
items = []
prices = []

while True:
    item = input("Enter food item (or 'done' to finish): ")
    if item == "done":
        break
    try:
        price = float(input("Enter price: "))
        if price < 0:
            print("Price cannot be negative.")
            continue
        items.append(item)
        prices.append(price)
    except ValueError:
        print("Invalid price.")

try:
    prev_orders = int(input("How many previous orders? "))
except ValueError:
    print("Invalid input, setting to 0.")
    prev_orders = 0

subtotal = sum(prices)
gst = subtotal * 0.18
delivery_fee = 30

if prev_orders > 5:
    discount = subtotal * 0.10
else:
    discount = 0

total = subtotal + gst + delivery_fee - discount

print("\n--- Receipt ---")
for i in range(len(items)):
    print(items[i], ": Rs", prices[i])
print("Subtotal:", subtotal)
print("GST (18%):", gst)
print("Delivery Fee:", delivery_fee)
print("Discount:", discount)
print("Total Bill:", total)