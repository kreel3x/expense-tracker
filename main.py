import json

FILE_NAME = "expenses.json"

expenses = []


def load_expenses():
    global expenses

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        expenses = []


def save_expenses():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4, ensure_ascii=False)


def add_expense():
    print("\n--- Add Expense ---")

    while True:
        try:
            amount = float(input("Amount: "))

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            break
        except ValueError:
            print("Please enter a valid number.")

    while True:
        category = input("Category: ").strip()

        if category:
            break

        print("Category cannot be empty.")

    while True:
        description = input("Description: ").strip()

        if description:
            break

        print("Description cannot be empty.")

    expense = {"amount": amount, "category": category, "description": description}

    expenses.append(expense)
    save_expenses()

    print("Expense added!")


def show_expenses():
    print("\n--- Expenses ---")

    if not expenses:
        print("No expenses yet.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. "
            f"{expense['amount']:.2f} | "
            f"{expense['category']} | "
            f"{expense['description']}"
        )


def show_total():
    total = sum(expense["amount"] for expense in expenses)

    print("\n--- Total ---")
    print(f"Total expenses: {total:.2f}")


def delete_expense():
    print("\n--- Delete Expense ---")

    if not expenses:
        print("No expenses to delete.")
        return

    show_expenses()

    while True:
        try:
            number = int(input("Enter expense number to delete: "))

            if 1 <= number <= len(expenses):
                break

            print("Invalid expense number.")
        except ValueError:
            print("Please enter a number.")

    deleted_expense = expenses.pop(number - 1)
    save_expenses()

    print(
        f"Deleted: "
        f"{deleted_expense['amount']:.2f} | "
        f"{deleted_expense['category']} | "
        f"{deleted_expense['description']}"
    )


load_expenses()


while True:
    print("\n=== Expense Tracker ===")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Show total")
    print("4. Delete expense")
    print("5. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        add_expense()

    elif choice == "2":
        show_expenses()

    elif choice == "3":
        show_total()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1-5.")
