print("Total Bill")

rice_quantity = int(input("Enter rice quantity: "))
rice_price = int(input("Enter rice price: "))

oil_quantity = int(input("Enter oil quantity: "))
oil_price = int(input("Enter oil price: "))

rice_cost = rice_quantity * rice_price
oil_cost = oil_quantity * oil_price

total_bill = rice_cost + oil_cost

print("Total bill =", total_bill)