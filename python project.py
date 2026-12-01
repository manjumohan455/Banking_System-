# Banking System Using Python

# Account details
username = "manju"
password = "1234"
balance = 1000.0

# Account Login
print("===== WELCOME TO PYTHON BANK =====")

entered_username = input("Enter username: ")
entered_password = input("Enter password: ")

if entered_username == username and entered_password == password:
    print("\nLogin successful!")
    while True:
        print("\n===== BANKING MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")

        # Check Balance
        if choice == "1":
            print("Current Balance:", balance)

        # Deposit Money
        elif choice == "2":
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                balance = balance + amount
                print("Deposit successful!")
                print("Updated Balance:", balance)
            else:
                print("Error: Deposit amount must be greater than zero.")

    # Withdraw Money
        elif choice == "3":
            amount = float(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Error: Withdrawal amount must be greater than zero.")

            elif amount > balance:
                print("Error: Insufficient balance.")

            else:
                balance = balance - amount
                print("Withdrawal successful!")
                print("Remaining Balance:", balance)

        # Exit
        elif choice == "4":
            print("Thank you for using Python Bank!")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")

else:
    print("Login failed! Invalid username or password.")
