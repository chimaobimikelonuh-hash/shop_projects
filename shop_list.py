grand_total = 0
items = []  

for i in range(3):
    item = input("What do you want to buy? ")
    price = float(input(f"What is the price of {item}? "))
    quantity = int(input(f"Quantity of {item}: "))

    total = price * quantity
    grand_total += total

    items.append(item) 

    print(f"Grand Total: £{grand_total:.2f}")

print("-----------------RECEIPT------------------")
print("")
print(f"Grand Total = {grand_total:.2f}")
print("")
print("------------------------------------------")
