# Property Agency Listing Manager

# 1. Store listings as a list of dictionaries
listings = [
    {
        "address": "14 Oak Avenue",
        "suburb": "Sandton",
        "price": 2500000,
        "bedrooms": 3,
        "bathrooms": 2,
        "type": "Apartment",
        "available": True
    },
    {
        "address": "8 Pine Street",
        "suburb": "Randburg",
        "price": 1200000,
        "bedrooms": 2,
        "bathrooms": 1,
        "type": "Townhouse",
        "available": True
    }
]

# 2. Add listing
def add_listing(listings, prop_dict):
    listings.append(prop_dict)
    print("Listing added successfully!")

# 3. Search suburb (case-insensitive)
def search_suburb(listings, suburb):
    return [l for l in listings if l["suburb"].lower() == suburb.lower() and l["available"]]

# 4. Filter and sort
def filter_and_sort(listings, max_price, min_beds):
    filtered = [l for l in listings if l["price"] <= max_price and l["bedrooms"] >= min_beds and l["available"]]
    return sorted(filtered, key=lambda x: x["price"])

# 5. Print listing card
def print_listing_card(prop):
    print("┌─────────────────────────────────────────┐")
    print(f"│ {prop['type'].upper()} — {prop['suburb'].title():<30} │")
    print(f"│ {prop['address']:<35} │")
    print(f"│ Price: R {prop['price']:,} │")
    print(f"│ {prop['bedrooms']} bed | {prop['bathrooms']} bath | Available: {'Yes' if prop['available'] else 'No'} │")
    print("└─────────────────────────────────────────┘")

# Bonus 1: Average price per suburb
def average_price_per_suburb(listings):
    suburb_prices = {}
    for l in listings:
        if l["available"]:
            suburb = l["suburb"].title()
            suburb_prices.setdefault(suburb, []).append(l["price"])
    for suburb, prices in suburb_prices.items():
        avg = sum(prices) / len(prices)
        print(f"Average price in {suburb}: R {avg:,.0f}")

# Bonus 2: Mark as sold
def mark_as_sold(listings, address):
    for l in listings:
        if l["address"].lower() == address.lower():
            l["available"] = False
            print(f"Listing at {address} marked as sold.")
            return
    print("Listing not found.")

# 6. Menu loop
while True:
    print("\nMenu:")
    print("1. View all listings")
    print("2. Search by suburb")
    print("3. Filter by price & bedrooms")
    print("4. Add a new listing")
    print("5. Average price per suburb (Bonus)")
    print("6. Mark listing as sold (Bonus)")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        for l in listings:
            if l["available"]:
                print_listing_card(l)

    elif choice == "2":
        suburb = input("Enter suburb: ")
        results = search_suburb(listings, suburb)
        for r in results:
            print_listing_card(r)

    elif choice == "3":
        max_price = int(input("Enter max price: "))
        min_beds = int(input("Enter minimum bedrooms: "))
        results = filter_and_sort(listings, max_price, min_beds)
        for r in results:
            print_listing_card(r)

    elif choice == "4":
        addr = input("Enter address: ")
        suburb = input("Enter suburb: ")
        price = int(input("Enter price: "))
        beds = int(input("Enter bedrooms: "))
        baths = int(input("Enter bathrooms: "))
        ptype = input("Enter property type: ")
        new_listing = {
            "address": addr,
            "suburb": suburb,
            "price": price,
            "bedrooms": beds,
            "bathrooms": baths,
            "type": ptype,
            "available": True
        }
        add_listing(listings, new_listing)

    elif choice == "5":
        average_price_per_suburb(listings)

    elif choice == "6":
        addr = input("Enter address to mark as sold: ")
        mark_as_sold(listings, addr)

    elif choice == "7":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")
