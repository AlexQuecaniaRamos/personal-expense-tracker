from expense_tracker.application.repositories import ExpenseRepository
from expense_tracker.domain.entities import Budget, Expense
from expense_tracker.domain.rules import Category


class InMemoryRepository(ExpenseRepository):
    def __init__(self):
        self.budgets: dict[Category, Budget] = {}
        self.expenses: list[Expense] = []

    def save_budget(self, budget: Budget) -> None:
        self.budgets[budget.category] = budget

    def get_budget(self, category: Category) -> Budget | None:
        return self.budgets.get(category)

    def save_expense(self, expense: Expense) -> None:
        self.expenses.append(expense)

    def list_expenses(
        self,
        month: str,
        category: Category | None = None,
    ) -> list[Expense]:
        expenses = [
            expense
            for expense in self.expenses
            if expense.date.isoformat()[:7] == month
            and (category is None or expense.category == category)
        ]

        return sorted(
            expenses,
            key=lambda expense: expense.date,
        )
