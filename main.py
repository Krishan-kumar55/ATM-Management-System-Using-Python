balance = 5000
print("====WELCOME TO ATM====")
print("1.check balance")
print("1.withdraw money")
choise = int(input("Enter your choice 1,2= "))
if choise == 1:
    print("Your balance is ₹",  balance)
elif choise == 2:
    amount = int(input("Enter your withdrawal amount"))
    if amount <= balance:
        balance = balance-amount
        print("Please collect your slip.")
        print("remaining balance:", balance)
    else:
        print("Insufficient balance!")