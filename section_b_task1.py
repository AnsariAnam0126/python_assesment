# Section B - Task 1: Delivery Fee Calculator

def calculate_bill():
    print("--- Food Delivery Fee Calculator ---")
    
    order_value = float(input("Enter order value (Rs): "))
    distance = float(input("Enter delivery distance (km): "))

    # Check for negative numbers
    if order_value < 0 or distance < 0:
        print("Error: Order value and distance cannot be negative.")
        return

    # Apply delivery fee rules
    if order_value >= 500:
        delivery_fee = 0.0
    elif distance <= 5:
        delivery_fee = 30.0
    else:
        delivery_fee = 60.0

    final_amount = order_value + delivery_fee

    print("\n--- Final Bill ---")
    print(f"Item Total     : Rs {order_value:.2f}")
    print(f"Delivery Fee   : Rs {delivery_fee:.2f}")
    print(f"Amount Payable : Rs {final_amount:.2f}")

calculate_bill()
