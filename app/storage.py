import json
from datetime import date
from .models import Expense

FILE_NAME = "expenses.json"

def load_expenses() -> list[Expense]:
    """
    Load expenses from a local JSON file.
    """
    try:
        with open(FILE_NAME, "r") as f:
            raw_data = json.load(f)
            return [
                Expense(
                    amount=item["amount"],
                    description=item["description"],
                    category=item["category"],
                    created_at=date.fromisoformat(item["created_at"]),
                )
                for item in raw_data
            ]
    except FileNotFoundError:
        return []


def save_expenses(expenses: list[Expense]) -> None:
    """
    Save expenses to a local JSON file.
    """
    with open(FILE_NAME, "w") as f:
        json.dump(
            [expense.__dict__ for expense in expenses],
            f,
            indent=2,
            default=str,
        )