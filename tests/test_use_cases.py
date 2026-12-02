from datetime import date
from decimal import Decimal

import pytest

from expense_tracker.application.dto import (
    DefineBudgetInput,
    ListExpensesInput,
    MonthlySummaryInput,
    RegisterExpenseInput,
)
from expense_tracker.application.use_cases import (
    DefineBudget,
    ListExpenses,
    MonthlySummary,
    RegisterExpense,
)
from expense_tracker.domain.exceptions import BusinessRuleError
from expense_tracker.infrastructure.memory_repository import (
    InMemoryRepository,
)


@pytest.fixture
def repository():
    return InMemoryRepository()


def register(repository, amount, category="ALIMENTACION"):
    return RegisterExpense(repository).execute(
        RegisterExpenseInput(
            Decimal(amount),
            category,
            date.today(),
            "Test expense",
        )
    )


def define_budget(repository, amount="500"):
    return DefineBudget(repository).execute(
        DefineBudgetInput(
            "ALIMENTACION",
            Decimal(amount),
        )
    )


def test_define_budget(repository):
    result = define_budget(repository)

    assert result.amount == Decimal("500")
    assert result.category == "ALIMENTACION"


def test_update_budget(repository):
    define_budget(repository, "500")

    result = define_budget(repository, "600")

    assert result.amount == Decimal("600")

    summary = MonthlySummary(repository).execute(
        MonthlySummaryInput(date.today().isoformat()[:7])
    )

    assert summary[0].budget == Decimal("600")


def test_expense_without_budget(repository):
    result = register(repository, "100")

    assert result.alert is None
    assert result.budget is None


def test_expense_below_threshold(repository):
    define_budget(repository)

    result = register(repository, "200")

    assert result.alert is None
    assert result.accumulated == Decimal("200")


def test_exact_alert_threshold(repository):
    define_budget(repository)

    register(repository, "200")
    result = register(repository, "190")

    assert result.accumulated == Decimal("390")
    assert result.alert == "CERCA DEL LÍMITE"


def test_exact_budget_limit(repository):
    define_budget(repository)

    register(repository, "200")
    register(repository, "200")

    result = register(repository, "100")

    assert result.accumulated == Decimal("500")
    assert result.alert == "CERCA DEL LÍMITE"


def test_exceeded_budget(repository):
    define_budget(repository)

    register(repository, "200")
    register(repository, "200")

    result = register(repository, "150")

    assert result.accumulated == Decimal("550")
    assert result.alert == "EXCEDIDO"


def test_exceeded_expense_is_still_saved(repository):
    define_budget(repository, "100")

    register(repository, "150")

    expenses = ListExpenses(repository).execute(
        ListExpensesInput(date.today().isoformat()[:7])
    )

    assert len(expenses) == 1
    assert expenses[0].amount == Decimal("150")


def test_list_expenses(repository):
    register(repository, "100")
    register(repository, "50", "TRANSPORTE")

    result = ListExpenses(repository).execute(
        ListExpensesInput(date.today().isoformat()[:7])
    )

    assert len(result) == 2


def test_list_expenses_by_category(repository):
    register(repository, "100")
    register(repository, "50", "TRANSPORTE")

    result = ListExpenses(repository).execute(
        ListExpensesInput(
            date.today().isoformat()[:7],
            "TRANSPORTE",
        )
    )

    assert len(result) == 1
    assert result[0].category == "TRANSPORTE"


def test_list_expenses_by_month(repository):
    RegisterExpense(repository).execute(
        RegisterExpenseInput(
            Decimal("50"),
            "TRANSPORTE",
            date(2025, 1, 10),
            "January expense",
        )
    )

    RegisterExpense(repository).execute(
        RegisterExpenseInput(
            Decimal("100"),
            "TRANSPORTE",
            date(2025, 2, 10),
            "February expense",
        )
    )

    result = ListExpenses(repository).execute(ListExpensesInput("2025-01"))

    assert len(result) == 1
    assert result[0].amount == Decimal("50")


def test_monthly_summary(repository):
    define_budget(repository)

    register(repository, "200")
    register(repository, "195")

    result = MonthlySummary(repository).execute(
        MonthlySummaryInput(date.today().isoformat()[:7])
    )

    assert len(result) == 5

    food = next(item for item in result if item.category == "ALIMENTACION")

    assert food.total == Decimal("395")
    assert food.budget == Decimal("500")
    assert food.remaining == Decimal("105")
    assert food.status == "CERCA DEL LÍMITE"


def test_summary_without_budget(repository):
    result = MonthlySummary(repository).execute(
        MonthlySummaryInput(date.today().isoformat()[:7])
    )

    assert all(item.status == "SIN PRESUPUESTO" for item in result)


def test_invalid_month(repository):
    with pytest.raises(BusinessRuleError):
        ListExpenses(repository).execute(ListExpensesInput("2026-13"))


def test_invalid_category(repository):
    with pytest.raises(BusinessRuleError):
        register(repository, "50", "SALUD")
