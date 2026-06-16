tables_num = int(input("How many tables are there? "))

# Store receipts and totals for reporting
all_receipts = []
report_data = []

for t in range(tables_num):
    print(f"\n--- Table {t+1} ---")
    items = []
    cost_of_item = []
    subtotal = 0
    discount = 0

    items_num = int(input("How many items were in the order?: "))

    for i in range(items_num):
        items.append(input(f"What was item {i + 1}? "))
    for i in range(items_num):
        cost = float(input(f"What was the cost of {items[i]}? "))
        cost_of_item.append(cost)
        subtotal += cost

    # Categorize order
    if subtotal < 50:
        output = "Small order"
    elif subtotal in range(50, 200):
        output = "Standard order"
    elif subtotal in range(200, 500):
        output = "Large order"
    else:
        output = "VIP order"
        discount_num = float(input("What percentage discount should be applied? "))
        discount = subtotal * (discount_num / 100)

    total_before_tax = subtotal - discount
    tax = total_before_tax * 0.15
    total = total_before_tax + tax

    # Save report data
    report_data.append({
        "table": t+1,
        "subtotal": subtotal,
        "discount": discount,
        "tax": tax,
        "total": total,
        "category": output
    })

    # Generate receipt
    output_receipt = f"""╔══════════════════════════════════════╗
║ KASI KITCHEN — TABLE {t+1:<3}             ║
╠══════════════════════════════════════╣
{"".join([f"║ {items[i]:<25} R {cost_of_item[i]:>8.2f} ║\n" for i in range(items_num)])}╠══════════════════════════════════════╣
║ Subtotal:   R{subtotal:>9.2f}               ║
{(f"║ Discount:   R{discount:>9.2f}               ║\n") if discount > 0 else ""}║ VAT (15%):  R{tax:>9.2f}               ║
║ TOTAL:      R{total:>9.2f}               ║
║ Category: {output:<27}║
╚══════════════════════════════════════╝"""

    print(output_receipt)
    all_receipts.append(output_receipt)

# Final Report
print("\n=== SUMMARY REPORT ===")
grand_total = 0
for data in report_data:
    print(f"Table {data['table']}: {data['category']} | Total: R{data['total']:.2f}")
    grand_total += data['total']

print(f"\nGrand Total for all tables: R{grand_total:.2f}")