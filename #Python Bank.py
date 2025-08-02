#python bank
print("Welcome to our python bank!")
print("Our bank can assist you with the following: ")
print("1. Creating an account")
print("2. Depositing money")
print("3. Withdrawing money")
print("4. Checking balance")
print("5. EXIT")

while True:
    choice=input("Enter your choice(1-5): ")
    if choice == "1":
        name=input("Enter full name: ")
        balance= int(input("Enter your balance: "))
    elif choice == "2":
        depositing_money=int(input("Enter money to be deposited: "))
        balance+=depositing_money
    elif choice == "3":
        withdraw_money=int(input("Enter amount to be withdrawed: "))
        if withdraw_money>balance:
            print("No balance!")
    elif choice == "4":
        print(f"Hi {name}! Your current balance is: ${balance} ")
    elif choice == "5":
        print(f"Exiting the bank!See you next time {name}😊")
        break
    
    