balance = int(input("Enter account balance: "))
withdrawal = int(input("Enter withdrawal amount: "))

if withdrawal <= balance:
    print("Withdrawal successful")
else:
    print("Insufficient balance")