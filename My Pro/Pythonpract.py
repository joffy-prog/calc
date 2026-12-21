
expenses = []

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add expense")
    print("2. View expenses")
    print("3. View total")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Expense name: ")
        amount = float(input("Amount (KSh): "))

        expenses.append({
            "name": name,
            "amount": amount
        })

        print("Expense added successfully!")

    elif choice == "2":
        for expense in expenses:
            print(
                expense["name"],
                "- KSh",
                expense["amount"]
            )

    elif choice == "3":
        total = sum(
            expense["amount"]
            for expense in expenses
        )
        print("Total spending: KSh", total)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
