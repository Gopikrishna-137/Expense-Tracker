
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


# 1. Load expenses
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
    return []


# 2. Save expenses
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# 3. Add expense
def add_expense(expenses):
    title = input("Enter expense name: ")

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero!")
            return
    except ValueError:
        print("Enter a valid amount!")
        return

    category = input("Enter category: ")
    date = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "title": title,
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


# 4. View expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses found!")
        return

    print("\n===== ALL EXPENSES =====")

    for i, expense in enumerate(expenses, start=1):
        print(
            f"{i}. {expense['title']} | "
            f"Rs.{expense['amount']:.2f} | "
            f"{expense['category']} | "
            f"{expense['date']}"
        )


# 5. Calculate total
def total_expenses(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total Expenses: Rs.{total:.2f}")


# 6. Search by name or category
def search_expense(expenses):
    keyword = input("Enter name or category: ").lower()

    found = False

    for expense in expenses:
        if (keyword in expense["title"].lower() or
                keyword in expense["category"].lower()):

            print(expense)
            found = True

    if not found:
        print("Expense not found!")


# 7. Monthly summary
def monthly_summary(expenses):
    month = input("Enter month (YYYY-MM): ")

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format!")
        return

    total = 0

    for expense in expenses:
        if expense["date"].startswith(month):
            total += expense["amount"]

    print(f"Total expenses for {month}: Rs.{total:.2f}")


# 8. Delete expense
def delete_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        number = int(input("Enter expense number to delete: "))

        if 1 <= number <= len(expenses):
            deleted = expenses.pop(number - 1)
            save_expenses(expenses)

            print(deleted["title"], "deleted successfully!")

        else:
            print("Invalid expense number!")

    except ValueError:
        print("Please enter a valid number!")


# Main program
def main():
    expenses = load_expenses()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Search Expense")
        print("5. Monthly Summary")
        print("6. Exit")
        print("7. Delete Expense")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            total_expenses(expenses)

        elif choice == "4":
            search_expense(expenses)

        elif choice == "5":
            monthly_summary(expenses)

        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break

        elif choice == "7":
            delete_expense(expenses)

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
