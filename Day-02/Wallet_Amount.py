wallet = int(input("Enter wallet amount: "))
price = int(input("Enter biryani price: "))

if wallet >= price:
    print("You can eat biryani")
else:
    print("You can eat tiffin")