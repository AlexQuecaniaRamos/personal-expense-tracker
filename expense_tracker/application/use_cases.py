import re
from datetime import date
from decimal import Decimal

from expense_tracker.application.dto import (
    BudgetOutput,
    DefineBudgetInput,
    ExpenseOutput,
    ListExpensesInput,
    MonthlySummaryInput,
    RegisterExpenseInput,
    RegisterExpenseOutput,
    SummaryOutput,
)
from expense_tracker.application.repositories import ExpenseRepository
from expense_tracker.domain.entities import Budget, Expense
from expense_tracker.domain.exceptions import BusinessRuleError
from expense_tracker.domain.rules import (
    BudgetStatus,
    Category,
    calculate_status,
)


def parse_category(value: str) -> Category:
    try:
        return Category(value.strip().upper())
    except ValueError as exc:
        raise BusinessRuleError(f"Categoría inexistente: {value}.") from exc


def validate_month(month: str) -> None:
    try:
        if not re.fullmatch(r"\d{4}-\d{2}", month):
            raise ValueError

        date.fromisoformat(f"{month}-01")

    except ValueError as exc:
        raise BusinessRuleError("El mes debe tener el formato AAAA-MM.") from exc


def to_expense_output(expense: Expense) -> ExpenseOutput:
    return ExpenseOutput(
        amount=expense.amount,
        category=expense.category.value,
        date=expense.date,
        description=expense.description,
    )


class DefineBudget:
    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(self, data: DefineBudgetInput) -> BudgetOutput:
        budget = Budget(
            category=parse_category(data.category),
            amount=data.amount,
        )

        self.repository.save_budget(budget)

        return BudgetOutput(
            category=budget.category.value,
            amount=budget.amount,
        )


class RegisterExpense:
    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(self, data: RegisterExpenseInput) -> RegisterExpenseOutput:
        expense = Expense(
            amount=data.amount,
            category=parse_category(data.category),
            date=data.date,
            description=data.description,
        )

        month = expense.date.isoformat()[:7]

        expenses = self.repository.list_expenses(month, expense.category)

        accumulated = (
            sum(
                (item.amount for item in expenses),
                Decimal("0"),
            )
            + expense.amount
        )

        budget = self.repository.get_budget(expense.category)
        budget_amount = budget.amount if budget else None

        status = calculate_status(accumulated, budget_amount)

        alert = None

        if status in (
            BudgetStatus.NEAR_LIMIT,
            BudgetStatus.EXCEEDED,
        ):
            alert = status.value

        self.repository.save_expense(expense)

        return RegisterExpenseOutput(
            expense=to_expense_output(expense),
            accumulated=accumulated,
            budget=budget_amount,
            alert=alert,
        )


class ListExpenses:
    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(self, data: ListExpensesInput) -> list[ExpenseOutput]:
        validate_month(data.month)

        category = parse_category(data.category) if data.category is not None else None

        expenses = self.repository.list_expenses(data.month, category)

        return [to_expense_output(expense) for expense in expenses]


class MonthlySummary:
    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(self, data: MonthlySummaryInput) -> list[SummaryOutput]:
        validate_month(data.month)

        results = []

        for category in Category:
            expenses = self.repository.list_expenses(data.month, category)

            total = sum(
                (item.amount for item in expenses),
                Decimal("0"),
            )

            budget = self.repository.get_budget(category)
            amount = budget.amount if budget else None

            remaining = amount - total if amount is not None else None

            status = calculate_status(total, amount)

            results.append(
                SummaryOutput(
                    category=category.value,
                    total=total,
                    budget=amount,
                    remaining=remaining,
                    status=status.value,
                )
            )

        return results
