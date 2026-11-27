# Section B - Task 2: Restaurant Menu Manager
menu = {
    "Paneer Burger": {"price": 180, "category": "Snacks"},
    "Masala Dosa": {"price": 90, "category": "Breakfast"},
    "Veg Biryani": {"price": 220, "category": "Main Course"},
    "Cold Coffee": {"price": 110, "category": "Beverages"},
    "Margherita Pizza": {"price": 250, "category": "Main Course"},
    "French Fries": {"price": 100, "category": "Snacks"}
}

def view_all_items():
    print(f"\n{'No.':<4} {'Dish Name':<20} {'Category':<15} {'Price (Rs)':<10}")
    print("-" * 52)
    for idx, (dish, info) in enumerate(menu.items(), start=1):
        print(f"{idx:<4} {dish:<20} {info['category']:<15} {info['price']:<10}")

def filter_by_category():
    cat = input("Enter category to filter (e.g., Snacks, Main Course): ").strip()
    found = False
    print(f"\n--- Dishes in '{cat}' ---")
    for dish, info in menu.items():
        if info['category'].lower() == cat.lower():
            print(f"- {dish}: Rs {info['price']}")
            found = True
    if not found:
        print("No dishes found in this category.")

def search_dish():
    name = input("Enter dish name to search: ").strip()
    for dish, info in menu.items():
        if dish.lower() == name.lower():
            print(f"Found: {dish} | Category: {info['category']} | Price: Rs {info['price']}")
            return
    print("Dish not found on the menu.")

while True:
    print("\n=== Restaurant Menu Manager ===")
    print("1. View all items")
    print("2. Filter items by category")
    print("3. Search for a dish by name")
    print("0. Exit")
    choice = input("Enter your choice: ").strip()

    if choice == '1':
        view_all_items()
    elif choice == '2':
        filter_by_category()
    elif choice == '3':
        search_dish()
    elif choice == '0':
        print("Exiting Menu Manager.")
        break
    else:
        print("Invalid choice. Please try again.")