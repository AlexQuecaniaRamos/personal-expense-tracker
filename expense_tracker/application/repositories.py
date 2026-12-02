from abc import ABC, abstractmethod

from expense_tracker.domain.entities import Budget, Expense
from expense_tracker.domain.rules import Category


class ExpenseRepository(ABC):
    @abstractmethod
    def save_budget(self, budget: Budget) -> None:
        pass

    @abstractmethod
    def get_budget(self, category: Category) -> Budget | None:
        pass

    @abstractmethod
    def save_expense(self, expense: Expense) -> None:
        pass

    @abstractmethod
    def list_expenses(
        self,
        month: str,
        category: Category | None = None,
    ) -> list[Expense]:
        pass
