name = input("Enter customer name: ")
balance = float(input("Enter initial balance: "))
deposit = float(input("Enter deposit amount: "))
balance = balance + deposit
withdraw = float(input("Enter withdrawal amount: "))
balance = balance - withdraw
print("\nCustomer Name:", name)
print("Updated Balance: Rs.", balance)