from datetime import date
from .models import Expense
from .rules import CATEGORY_RULES

def categorize(description: str) -> str:
    """
    Determine the category of an expense based on its description.
    """
    text = description.lower()

    for category, keywords in CATEGORY_RULES.items():
        for keyword in keywords:
            if keyword in text:
                return category

    return "Other"


def create_expense(amount: float, description: str) -> Expense:
    """
    Create an Expense object with an auto-assigned category.
    """
    category = categorize(description)
    return Expense(
        amount=amount,
        description=description,
        category=category,
        created_at=date.today(),
    )
    
def summarize_by_category(expenses):
    """
    Return total amount spent per category.
    """
    summary = {}

    for expense in expenses:
        summary[expense.category] = (
            summary.get(expense.category, 0) + expense.amount
        )

    return summary