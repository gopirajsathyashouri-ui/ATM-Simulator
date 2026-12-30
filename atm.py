
print("----Welcome to SBI ATM----")
print("Please insert the card")
print("Please select language")

languages = ["1.English", "2.Telugu", "3.Hindi"]

while True:
    print()
    for language in languages:
        print(language)

    try:
        lang_choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if lang_choice == 1:
        print("You selected English")
        break
    elif lang_choice == 2:
        print("You selected Telugu")
        break
    elif lang_choice == 3:
        print("You selected Hindi")
        break
    else:
        print("Enter valid choice")

balance = 10000
PIN = 2345

while True:
    print("\n----- SBI ATM SERVICES -----")

    services = [
        "1.Cash Withdrawal",
        "2.Balance Enquiry",
        "3.Cash Deposit",
        "4.PIN Change",
        "5.Exit"
    ]

    for service in services:
        print(service)

    print()

    try:
        service_choice = int(input("Enter your service: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    
    if service_choice == 1:
        print("Select account type:")

        accounts = ["1.Savings", "2.Current"]

        for account in accounts:
            print(account)

        try:
            account_type = int(input("Enter account type: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if account_type == 1:
            print("Savings Account")
        elif account_type == 2:
            print("Current Account")
        else:
            print("Invalid account type")
            continue

        try:
            withdrawal_amount = int(input("Enter withdrawal amount: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if withdrawal_amount <= 0:
            print("Enter a valid amount")

        elif withdrawal_amount > balance:
            print("Insufficient balance")

        else:
            try:
                Enter_pin = int(input("Enter your PIN: "))
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue

            if Enter_pin == PIN:
                balance -= withdrawal_amount

                print("Transaction successful")
                print("Please collect your cash")
                print(f"Withdrawal amount: Rs. {withdrawal_amount}")
                print(f"Remaining balance: Rs. {balance}")
            else:
                print("Incorrect PIN")


    elif service_choice == 2:
        try:
            Enter_pin = int(input("Enter your PIN: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if Enter_pin == PIN:
            print(f"Your available balance: Rs. {balance}")
        else:
            print("Invalid PIN")

    
    elif service_choice == 3:
        try:
            Enter_pin = int(input("Enter your PIN: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if Enter_pin == PIN:
            try:
                deposit_amount = int(input("Enter deposit amount: "))
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue

            if deposit_amount <= 0:
                print("Enter a valid deposit amount")
            else:
                balance += deposit_amount

                print("Deposited successfully")
                print(f"Deposited amount: Rs. {deposit_amount}")
                print(f"Available balance: Rs. {balance}")
        else:
            print("Invalid PIN")

    elif service_choice == 4:
        try:
            Enter_pin = int(input("Enter your existing PIN: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if Enter_pin == PIN:
            try:
                new_pin = int(input("Enter 4-digit new PIN: "))
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue

            if 1000 <= new_pin <= 9999:
                try:
                    verified_pin = int(input("Confirm your new PIN: "))
                except ValueError:
                    print("Invalid input. Please enter a number.")
                    continue

                if new_pin == verified_pin:
                    PIN = new_pin
                    print("PIN changed successfully")
                else:
                    print("PINs do not match")
            else:
                print("Enter a valid 4-digit PIN")
        else:
            print("Invalid PIN")

    elif service_choice == 5:
        print("Please remove your card carefully")
        print("Thank you for using SBI ATM")
        break

    else:
        print("Invalid service choice")






