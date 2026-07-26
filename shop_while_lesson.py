def get_item():
    product = input("What do you want ('end' to finish): ")
    if product == "end":
        return None, None, None

    price = float(input(f"Enter price for {product}: "))
    quantity = int(input(f"Enter quantity of {product}: "))
    return product, price, quantity

def calculate_totals(prices, quantities):
    totals = []
    grand_total = 0

    for i in range(len(prices)):
        total = prices[i] * quantities[i]
        totals.append(total)
        grand_total += total
 
    return totals, grand_total

def apply_discount(item_count, grand_total):
    if item_count >= 10 and grand_total >= 100:
        discount = grand_total * 0.15
        return grand_total - discount, discount
    return grand_total, 0

def print_receipt(items, prices, quantities, totals, grand_total, discount):
    print("******************RECEIPT******************")

    for i in range(len(items)):
        print(f"{items[i]} x{quantities[i]} @{prices[i]} : £{totals[i]:.2f}")

    print("*****************************************************")
    if discount > 0:
        print(f"Discount applied: -£{discount:.2f}")
    print(f"Grand Total: £{grand_total:.2f}")
    print("*****************************************************")

items = []
prices = []
quantities = []

while True:
    product, price, quantity = get_item()
    if product is None:
        break

    items.append(product)
    prices.append(price)
    quantities.append(quantity)


if len(items) == 0:
    print("No items entered.")
else:
    totals, grand_total = calculate_totals(prices, quantities)
    final_total, discount = apply_discount(len(items), grand_total)
    print_receipt(items, prices, quantities, totals, final_total, discount)

