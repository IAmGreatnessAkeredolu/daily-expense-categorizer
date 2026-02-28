from app.core import create_expense
from app.storage import load_expenses, save_expenses


def main():
    print("💸 Daily Expense Categorizer")

    expenses = load_expenses()

    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount.")
        return

    description = input("Description: ")

    expense = create_expense(amount, description)
    expenses.append(expense)

    save_expenses(expenses)

    print("\nSaved!")
    print(f"{expense.description} → {expense.category} (${expense.amount:.2f})")


if __name__ == "__main__":
    main()