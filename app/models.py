from dataclasses import dataclass
from datetime import date

@dataclass
class Expense:
    amount: float
    description: str
    category: str
    created_at: date
    
    