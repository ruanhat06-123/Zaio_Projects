product_name = [];
product_price = [];
product_quantity = [];
product_total = [];
num_products = 0;

while num_products < 3:
    num_products = int(input('How many products would you like to add to your inventory list: '))
    if num_products < 3:
        print('You cannot have less than 3 products');

for x in range(num_products):
    name = input(f'Enter the name of product {x + 1}: ');
    product_name.append(name.title());

for y in range(num_products):
    price = float(input(f'Enter the price of {product_name[y].lower()}: R'));
    product_price.append(price);

for z in range(num_products):
    quantity = int(input(f"Enter the quantity of {product_name[z].lower()}'s: "));
    product_quantity.append(quantity);

# Calculate totals
for x in range(num_products):
    product_total.append(product_price[x] * product_quantity[x]);

total_value = sum(product_total);
most_expensive = product_name[product_price.index(max(product_price))];

line = '═' * 55;

report_lines = [
    f"╔{line}╗",
    f"║{'SPAZATRACK STOCK REPORT':^55}║",
    f"╠{line}╣",
    f"║ {'Product':<12} {'Price':<12} {'Qty':<8} {'Total Value':<18} ║",
    f"╠{line}╣"
]

for x in range(num_products):
    report_lines.append(
        f"║ {product_name[x]:<12} R{product_price[x]:<10.2f} {product_quantity[x]:<8} R{product_price[x] * product_quantity[x]:<18.2f} ║"
    )


report_lines += [
    f"╠{line}╣",
    f"║ {'Total Stock Value:':<20} R{total_value:<31.2f} ║",
    f"║ {'Most Expensive:':<20} {most_expensive:<32} ║",
    f"╚{line}╝"
]

report = "\n".join(report_lines);
print(report);