grand_total = 0

item1 = input("What do you want to buy? ")
price1 = float(input(f"What is the price of {item1}? "))
quantity1 = int(input(f"Quantity of {item1}: "))
total1 = price1 * quantity1
grand_total = grand_total + total1
print(f"Grand Total : £{grand_total:.2f}")
grand_total += total1

item2 = input("What do you want to buy? ")
price2 = float(input(f"What is the price of {item2}? "))
quantity2 = int(input(f"Quantity of {item2}: "))
total2 = price2 * quantity2
grand_total = grand_total + total2
print(f"Grand Total : £{grand_total:.2f}")

item3 = input("What do you want to buy? ")
price3 = float(input(f"What is the price of {item3}? "))
quantity3 = int(input(f"Quantity of {item3}: "))
total3 = price3 * quantity3 
grand_total = grand_total + total3
print(f"Grand Total : £{grand_total:.2f}")

print("*************RECEIPT************")
print("********************************")
print("                                 ")
print(f"{item1} x{quantity1} @{price1} : £{total1:.2f}")
print(f"{item2} x{quantity2} @{price2} : £{total2:.2f}")
print(f"{item3} x{quantity3} @{price3} : £{total3:.2f}")
print("                                 ")
print("********************************")
print("********************************")
print(f"Grand Total : £{grand_total:.2f}")
