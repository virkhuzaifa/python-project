from array import array
customers = ["Ali", "fayzan", "Huzaifa"]
balances = {
    "Ali": 5000,
    "Ahmed": 8000,
    "Huzaifa": 3000
}
account_types = ("Saving", "Current", "Business")
account_numbers = array('i', [1001, 1002, 1003])

def menu():
    print("\n===== Bank Account Management System =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Search Account")
    print("6. Display All Accounts")
    print("7. Richest Customer")
    print("8. Lowest Balance")
    print("9. Remove Duplicate Account Holders")
    print("10. Show Account Types")
    print("11. Show Account Numbers")
    print("12. Exit")

while True:

    menu()

    choice = input("Enter Your Choice: ")
    if choice == "1":
        name = input("Enter Customer Name: ").title()
        account_no = int(input("Enter Account Number: "))
        balance = float(input("Enter Opening Balance: "))

        customers.append(name)
        account_numbers.append(account_no)
        balances[name] = balance

        print("Account Created Successfully!")

    elif choice == "2":
        name = input("Enter Customer Name: ").title()

        if name in balances:
            amount = float(input("Enter Deposit Amount: "))
            balances[name] += amount
            print("Amount Deposited Successfully!")
            print("New Balance =", balances[name])
        else:
            print("Customer Not Found!")

    # Withdraw Money
    elif choice == "3":
        name = input("Enter Customer Name: ").title()

        if name in balances:
            amount = float(input("Enter Withdraw Amount: "))

            if amount <= balances[name]:
                balances[name] -= amount
                print("Withdrawal Successful!")
                print("Remaining Balance =", balances[name])
            else:
                print("Insufficient Balance!")
        else:
            print("Customer Not Found!")
    elif choice == "4":
        name = input("Enter Customer Name: ").title()

        if name in balances:
            print("Balance =", balances[name])
        else:
            print("Customer Not Found!")
    elif choice == "5":
        name = input("Enter Customer Name: ").title()

        if name in customers:
            index = customers.index(name)

            print("\nAccount Found")
            print("Customer Name :", name)
            print("Account Number:", account_numbers[index])
            print("Balance       :", balances[name])
        else:
            print("Customer Not Found!")
    elif choice == "6":
        print("\n----- Customer Accounts -----")

        for i in range(len(customers)):
            print("Account No :", account_numbers[i])
            print("Name       :", customers[i])
            print("Balance    :", balances[customers[i]])
            print("----------------------------")
    elif choice == "7":
        highest = max(balances.values())

        print("\nRichest Customer:")
        for name, balance in balances.items():
            if balance == highest:
                print(name, ":", balance)
    elif choice == "8":
        lowest = min(balances.values())

        print("\nCustomer with Lowest Balance:")
        for name, balance in balances.items():
            if balance == lowest:
                print(name, ":", balance)
    elif choice == "9":
        customers = list(set(customers))
        print("Duplicate Account Holders Removed Successfully!")

    elif choice == "10":
        print("\nAccount Types:")
        for account in account_types:
            print(account)
    elif choice == "11":
        print("\nAccount Numbers:")
        for number in account_numbers:
            print(number)

    elif choice == "12":
        print("Thank You!")
        print("Program Closed Successfully.")
        break
    else:
        print("Invalid Choice! Please Try Again.")