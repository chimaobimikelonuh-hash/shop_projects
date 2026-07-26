inventory = {"Totem Of Undying" : 25,
             "Enderpearl" : 12,
             "Eye Of Ender" : 17,
             "Wither Skull" : 15,
             "Netherite" : 11,
             "Wind Charge" : 7}


name = input("Welcome! What is your name? ")

print(f"Hello {name}! Here is the current shop inventory:")


for item, quantity in inventory.items():
    print(f"{item}: {quantity}")

print("--------------------------------------")


product = input("Which product are you looking for? ").strip().title()

if product in inventory:
    print(f"{product} is available with {inventory[product]} in stock.")
else:
    print("Product not found.")
    choice = input("Do you want to add this item? (yes/no)").lower().strip()
    if choice.lower == "yes": 
        inventory[product] = quantity
        print(f"{product} has been added with {quantity} in stock.") 


Buy_More_Items = input("Do you want to buy more of this item? (yes/no): ").lower().strip()

if Buy_More_Items.lower() == "yes":
    amount = int(input("How many do you want? "))
    if amount <= inventory[product]:
        print(f"You bought {amount} {product}s).")
        inventory[product] += amount
    else:
        print("Not enough in stock.")
else:
    print("Okay, no purchase was made.")

print("--------------------------------------")
    

for item in list(inventory.keys()):
    if inventory[item] == 0:
        del inventory[item]


highest_stock_item = max(inventory, key=inventory.get)

see_highest_stock_item = input("Do you want to view the highest stock this item? (yes/no): ").lower().strip()
if see_highest_stock_item == "yes":
   print(f" Item with the highest stock: {highest_stock_item} ({inventory[highest_stock_item]})")


low_stock_items = {key: value for key, value in inventory.items() if value < 10}

if low_stock_items:
    highest_quality_item = max(low_stock_items, key=low_stock_items.get)
    print(f"Highest quality item (luxury): {highest_quality_item} ({low_stock_items[highest_quality_item]})")
else:
    print("No luxury items (below 10 stock).")


total_stock = sum(inventory.values())
print(f"Total items remaining in stock: {total_stock}")

print("Updated Inventory:")
for item, quantity in inventory.items():
    print(f"{item}: {quantity}")
