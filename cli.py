from app.core import create_expense, summarize_by_category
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
    
    print("\n📊 Summary by category:")
    summary = summarize_by_category(expenses)

    for category, total in summary.items():
        print(f"- {category}: ${total:.2f}")

    print("\nSaved!")
    print(f"{expense.description} → {expense.category} (${expense.amount:.2f})")


if __name__ == "__main__":
    main()