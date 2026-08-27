import json
from datetime import date

DATA_FILE = "expenses.json"


def load_expenses():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4, ensure_ascii=False)


def get_amount():
    while True:
        try:
            amount = float(input("Amount: "))

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            return amount

        except ValueError:
            print("Please enter a valid number.")


def get_text(prompt):
    while True:
        text = input(prompt).strip()

        if text:
            return text

        print("This field cannot be empty.")


def add_expense(expenses):
    print("\n--- Add Expense ---")

    amount = get_amount()
    category = get_text("Category: ")
    description = get_text("Description: ")

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date.today().isoformat(),
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added!")


def show_expenses(expenses_to_show=None):
    print("\n--- Expenses ---")

    if expenses_to_show is None:
        expenses_to_show = expenses

    if not expenses_to_show:
        print("No expenses yet.")
        return

    for index, expense in enumerate(expenses_to_show, start=1):
        print(
            f"{index}. "
            f"{expense['amount']:.2f} | "
            f"{expense['category']} | "
            f"{expense['description']} | "
            f"{expense['date']}"
        )


def show_total(expenses):
    total = sum(expense["amount"] for expense in expenses)

    print("\n--- Total ---")
    print(f"Total expenses: {total:.2f}")


def delete_expense(expenses):
    print("\n--- Delete Expense ---")

    if not expenses:
        print("No expenses to delete.")
        return

    show_expenses(expenses)

    while True:
        try:
            number = int(input("Enter expense number to delete: "))

            if 1 <= number <= len(expenses):
                break

            print("Invalid expense number.")

        except ValueError:
            print("Please enter a number.")

    deleted_expense = expenses.pop(number - 1)
    save_expenses(expenses)

    print(
        f"Deleted: "
        f"{deleted_expense['amount']:.2f} | "
        f"{deleted_expense['category']} | "
        f"{deleted_expense['description']}"
    )


def edit_expense(expenses):
    print("\n--- Edit Expense ---")

    if not expenses:
        print("No expenses to edit.")
        return

    show_expenses(expenses)

    while True:
        try:
            number = int(input("Enter expense number to edit: "))

            if 1 <= number <= len(expenses):
                break

            print("Invalid expense number.")

        except ValueError:
            print("Please enter a number.")

    expense = expenses[number - 1]

    print("\nEnter new values:")

    expense["amount"] = get_amount()
    expense["category"] = get_text("Category: ")
    expense["description"] = get_text("Description: ")

    save_expenses(expenses)

    print("Expense updated!")


def filter_by_category(expenses):
    print("\n--- Filter by Category ---")

    if not expenses:
        print("No expenses yet.")
        return

    category = get_text("Category: ")

    filtered_expenses = [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

    show_expenses(filtered_expenses)


def show_statistics(expenses):
    print("\n--- Statistics ---")

    if not expenses:
        print("No expenses yet.")
        return

    total = sum(expense["amount"] for expense in expenses)
    average = total / len(expenses)

    categories = {}

    for expense in expenses:
        category = expense["category"]
        categories[category] = categories.get(category, 0) + expense["amount"]

    print(f"Number of expenses: {len(expenses)}")
    print(f"Total spent: {total:.2f}")
    print(f"Average expense: {average:.2f}")

    print("\nBy category:")

    for category, amount in categories.items():
        print(f"- {category}: {amount:.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expense")
        print("2. Show expenses")
        print("3. Show total")
        print("4. Delete expense")
        print("5. Edit expense")
        print("6. Filter by category")
        print("7. Show statistics")
        print("8. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses)

        elif choice == "4":
            delete_expense(expenses)

        elif choice == "5":
            edit_expense(expenses)

        elif choice == "6":
            filter_by_category(expenses)

        elif choice == "7":
            show_statistics(expenses)

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
