chest = int(input("Enter chest size: "))

if chest < 36:
    print("Small size")
elif chest <= 40:
    print("Medium size")
else:
    print("Large size")