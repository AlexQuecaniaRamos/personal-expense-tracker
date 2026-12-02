from datetime import date
from decimal import Decimal

from expense_tracker.application.dto import (
    DefineBudgetInput,
    RegisterExpenseInput,
)
from expense_tracker.application.use_cases import (
    DefineBudget,
    RegisterExpense,
)
from expense_tracker.domain.rules import Category
from expense_tracker.infrastructure.sqlite_repository import (
    SQLiteRepository,
)


def test_budget_persistence(tmp_path):
    database = tmp_path / "test.db"

    repository = SQLiteRepository(database)

    DefineBudget(repository).execute(
        DefineBudgetInput(
            "ALIMENTACION",
            Decimal("500"),
        )
    )

    reopened_repository = SQLiteRepository(database)

    budget = reopened_repository.get_budget(Category.ALIMENTACION)

    assert budget is not None
    assert budget.amount == Decimal("500")


def test_expense_persistence(tmp_path):
    database = tmp_path / "test.db"

    repository = SQLiteRepository(database)

    RegisterExpense(repository).execute(
        RegisterExpenseInput(
            Decimal("150.50"),
            "TRANSPORTE",
            date.today(),
            "Transport expense",
        )
    )

    reopened_repository = SQLiteRepository(database)

    expenses = reopened_repository.list_expenses(date.today().isoformat()[:7])

    assert len(expenses) == 1
    assert expenses[0].amount == Decimal("150.50")
    assert expenses[0].description == "Transport expense"


def test_sqlite_budget_update(tmp_path):
    repository = SQLiteRepository(tmp_path / "test.db")

    use_case = DefineBudget(repository)

    use_case.execute(
        DefineBudgetInput(
            "ALIMENTACION",
            Decimal("500"),
        )
    )

    use_case.execute(
        DefineBudgetInput(
            "ALIMENTACION",
            Decimal("800"),
        )
    )

    budget = repository.get_budget(Category.ALIMENTACION)

    assert budget is not None
    assert budget.amount == Decimal("800")


def test_sqlite_category_filter(tmp_path):
    repository = SQLiteRepository(tmp_path / "test.db")

    use_case = RegisterExpense(repository)

    use_case.execute(
        RegisterExpenseInput(
            Decimal("100"),
            "ALIMENTACION",
            date.today(),
            "Food",
        )
    )

    use_case.execute(
        RegisterExpenseInput(
            Decimal("50"),
            "TRANSPORTE",
            date.today(),
            "Transport",
        )
    )

    expenses = repository.list_expenses(
        date.today().isoformat()[:7],
        Category.TRANSPORTE,
    )

    assert len(expenses) == 1
    assert expenses[0].amount == Decimal("50")
