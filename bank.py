accounts = {}

while True:
    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. View All Accounts")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        acc_no = int(input("Enter Account Number: "))

        if acc_no in accounts:
            print("Account already exists!")
        else:
            name = input("Enter Account Holder Name: ")

            accounts[acc_no] = {
                "name": name,
                "balance": 0
            }

            print("Account Created Successfully!")

    elif choice == "2":
        acc_no = int(input("Enter Account Number: "))

        if acc_no in accounts:
            amount = float(input("Enter Amount to Deposit: "))
            accounts[acc_no]["balance"] += amount
            print("Deposit Successful!")
        else:
            print("Account Not Found!")

    elif choice == "3":
        acc_no = int(input("Enter Account Number: "))

        if acc_no in accounts:
            amount = float(input("Enter Amount to Withdraw: "))

            if amount <= accounts[acc_no]["balance"]:
                accounts[acc_no]["balance"] -= amount
                print("Withdrawal Successful!")
            else:
                print("Insufficient Balance!")
        else:
            print("Account Not Found!")

    elif choice == "4":
        acc_no = int(input("Enter Account Number: "))

        if acc_no in accounts:
            print("\nAccount Details")
            print("Name:", accounts[acc_no]["name"])
            print("Balance:", accounts[acc_no]["balance"])
        else:
            print("Account Not Found!")

    elif choice == "5":
        if len(accounts) == 0:
            print("No Accounts Available!")
        else:
            print("\n===== ALL ACCOUNTS =====")
            for acc_no, details in accounts.items():
                print(f"Account No: {acc_no}")
                print(f"Name: {details['name']}")
                print(f"Balance: {details['balance']}")
                print("------------------------")

    elif choice == "6":
        print("Thank You for Using Bank Management System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")