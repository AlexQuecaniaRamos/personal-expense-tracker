from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class DefineBudgetInput:
    category: str
    amount: Decimal


@dataclass(frozen=True)
class RegisterExpenseInput:
    amount: Decimal
    category: str
    date: date
    description: str


@dataclass(frozen=True)
class ListExpensesInput:
    month: str
    category: str | None = None


@dataclass(frozen=True)
class MonthlySummaryInput:
    month: str


@dataclass(frozen=True)
class BudgetOutput:
    category: str
    amount: Decimal


@dataclass(frozen=True)
class ExpenseOutput:
    amount: Decimal
    category: str
    date: date
    description: str


@dataclass(frozen=True)
class RegisterExpenseOutput:
    expense: ExpenseOutput
    accumulated: Decimal
    budget: Decimal | None
    alert: str | None


@dataclass(frozen=True)
class SummaryOutput:
    category: str
    total: Decimal
    budget: Decimal | None
    remaining: Decimal | None
    status: str
