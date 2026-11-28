
name = input("Enter customer name: ")
balance = float(input("Enter initial balance: "))

deposit = float(input("Enter deposit amount: "))
balance = balance + deposit

withdraw = float(input("Enter withdrawal amount: "))

if balance - withdraw >= 2000:
    balance = balance - withdraw
    print("Withdrawal successful")
else:
    print("Insufficient balance! Minimum balance is Rs. 2000")

print("\nCustomer Name:", name)
print("Updated Balance: Rs.", balance)
