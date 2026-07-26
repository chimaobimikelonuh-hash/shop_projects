items =[]
prices = []
quantities = []
totals = []
grand_total = 0
product = ""

while product != "end":
    product = input("What do you want ('end' to finish): ")
    if product == "end":
        break

    price = float(input(f"Enter price for {product}: "))
    quantity = int(input(f"Enter quantity of {product}: "))
    items.append(product)
    prices.append(price)
    quantities.append(quantity)
    total = (price * quantity)
    grand_total += total

if(len(items) != 0):
    print("**********************RECEIPT********************************")
    print("*************************************************************")

    # i = 0
    # while i <len(items):
    #     print(f"{items[i]} x{quantities[i]} @{prices[i]} : £{quantities[i] * prices[i]:.2f}")
    #     i+=1

    for i in range(len(items)):
        print(f"{items[i]} x{quantities[i]} @{prices[i]} : £{quantities[i] * prices[i]:.2f}")
        
    print("")
    print("*************************************************************")
    print(f"Grand Total: {grand_total: .2f}")
    print("*************************************************************")
