#10% discount on price 1000 or more
price = float(input("Enter the price of the item: "))
if price >= 1000:
    discount = price * 0.10
    print("Discount: $", discount)
else:
    print("No discount available.")