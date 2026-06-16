import os

# Default inventory kept separate so it never gets overwritten
DEFAULT_INVENTORY = {
    "Laptop": {"category": "Computers", "price": 12999, "stock": 5},
    "Mouse": {"category": "Accessories", "price": 349, "stock": 20},
    "Keyboard": {"category": "Accessories", "price": 599, "stock": 10}
}

def display_inventory(inventory):
    print("\n=== TECHMART INVENTORY ===")
    print(f"{'Product':<20}{'Category':<15}{'Price':<10}{'Stock':<10}")
    print("─" * 60)
    for name, details in inventory.items():
        status = ""
        if details["stock"] == 0:
            status = "*** OUT OF STOCK"
        elif details["stock"] <= 5:
            status = "*** LOW STOCK"
        print(f"{name:<20}{details['category']:<15}R {details['price']:<8.2f}{details['stock']:<10}{status}")

def search_product(inventory, query):
    results = {name: details for name, details in inventory.items() if query.lower() in name.lower()}
    return results

def add_product(inventory, name, category, price, stock):
    if name in inventory:
        print(f"{name} already exists. Use the update option instead.")
    else:
        inventory[name] = {"category": category, "price": price, "stock": stock}
        print(f"Added {name} → {inventory[name]}")

def update_product(inventory, name, category, price, stock):
    if name in inventory:
        inventory[name]["category"] = category
        inventory[name]["price"] = price
        inventory[name]["stock"] = stock
        print(f"Updated {name} → {inventory[name]}")
    else:
        print(f"{name} not found. Use the add option instead.")

def total_inventory_value(inventory):
    total = sum(details["price"] * details["stock"] for details in inventory.values())
    print(f"\nTotal Inventory Value: R {total:.2f}")

def save_inventory(inventory, filename="inventory.txt"):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            for name, details in inventory.items():
                f.write(f"{name}|{details['category']}|{details['price']}|{details['stock']}\n")
        print(f"Inventory saved to {filename}")
    except Exception as e:
        print("Error saving inventory:", e)

def load_inventory(filename="inventory.txt"):
    data = {}
    if os.path.exists(filename):
        try:
            with open(filename, "r", encoding="utf-8") as f:
                for line in f:
                    parts = line.strip().split("|")
                    if len(parts) == 4:
                        name, category, price, stock = parts
                        data[name] = {"category": category, "price": float(price), "stock": int(stock)}
            if data:
                print(f"Inventory loaded from {filename}")
                return data
            else:
                print("File was empty. Using default inventory.")
        except Exception as e:
            print("Error loading inventory:", e)
    else:
        print("No saved inventory file found. Starting with default inventory.")
    return DEFAULT_INVENTORY.copy()

# --- Program Start ---
inventory = load_inventory()

while True:
    print("\n=== TECHMART MENU ===")
    print("1. View product list")
    print("2. Search product")
    print("3. Add product")
    print("4. Update product")
    print("5. Calculate total inventory value")
    print("6. Save inventory to file")
    print("7. Exit")

    choice = input("Select an option (1-7): ")

    if choice == "1":
        display_inventory(inventory)
    elif choice == "2":
        query = input("Enter product name to search: ")
        results = search_product(inventory, query)
        if results:
            print("\nSearch Results:")
            for name, details in results.items():
                print(f"{name} — R{details['price']} (Stock: {details['stock']})")
        else:
            print("No products found.")
    elif choice == "3":
        name = input("Enter product name: ")
        category = input("Enter product category: ")
        price = float(input("Enter product price: "))
        stock = int(input("Enter stock: "))
        add_product(inventory, name, category, price, stock)
    elif choice == "4":
        name = input("Enter product name to update: ")
        category = input("Enter new category: ")
        price = float(input("Enter new price: "))
        stock = int(input("Enter new stock: "))
        update_product(inventory, name, category, price, stock)
    elif choice == "5":
        total_inventory_value(inventory)
    elif choice == "6":
        save_inventory(inventory)
    elif choice == "7":
        print("Exiting TechMart Inventory Manager. Goodbye!")
        break
    else:
        print("Invalid option. Please try again.")
