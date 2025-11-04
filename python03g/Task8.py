balance = 1000.00

while True:
    print("\nATM Menu:")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    
    choice = input("Choice: ")
    
    if choice == "1":
        print(f"Your balance: ${round(balance, 2)}")
    
    elif choice == "2":
        deposit = float(input("Deposit amount: $"))
        balance += deposit
        print(f"New balance: ${round(balance, 2)}")
    
    elif choice == "3":
        withdraw = float(input("Withdraw amount: $"))
        if withdraw > balance:
            print("Insufficient funds! Withdrawal denied.")
        else:
            balance -= withdraw
            print(f"New balance: ${round(balance, 2)}")
    
    elif choice == "4":
        print("Thank you for using our ATM!")
        break
    
    else:
        print("Invalid choice. Please select 1–4.")
