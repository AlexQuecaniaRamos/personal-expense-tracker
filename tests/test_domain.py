from datetime import date, timedelta
from decimal import Decimal

import pytest

from expense_tracker.domain.entities import Budget, Expense
from expense_tracker.domain.exceptions import BusinessRuleError
from expense_tracker.domain.rules import Category


def test_valid_expense():
    expense = Expense(
        Decimal("100"),
        Category.ALIMENTACION,
        date.today(),
        "Almuerzo",
    )

    assert expense.amount == Decimal("100")


def test_zero_expense_is_rejected():
    with pytest.raises(BusinessRuleError):
        Expense(
            Decimal("0"),
            Category.ALIMENTACION,
            date.today(),
            "Invalid expense",
        )


def test_negative_expense_is_rejected():
    with pytest.raises(BusinessRuleError):
        Expense(
            Decimal("-10"),
            Category.ALIMENTACION,
            date.today(),
            "Invalid expense",
        )


def test_maximum_expense_is_accepted():
    expense = Expense(
        Decimal("200"),
        Category.TRANSPORTE,
        date.today(),
        "Transport",
    )

    assert expense.amount == Decimal("200")


def test_expense_above_maximum_is_rejected():
    with pytest.raises(BusinessRuleError):
        Expense(
            Decimal("200.01"),
            Category.ALIMENTACION,
            date.today(),
            "Invalid expense",
        )


def test_invalid_category_is_rejected():
    with pytest.raises(BusinessRuleError):
        Expense(
            Decimal("50"),
            "SALUD",
            date.today(),
            "Invalid category",
        )


def test_future_date_is_rejected():
    tomorrow = date.today() + timedelta(days=1)

    with pytest.raises(BusinessRuleError):
        Expense(
            Decimal("50"),
            Category.EDUCACION,
            tomorrow,
            "Future expense",
        )


def test_valid_budget():
    budget = Budget(
        Category.ALIMENTACION,
        Decimal("500"),
    )

    assert budget.amount == Decimal("500")


def test_zero_budget_is_rejected():
    with pytest.raises(BusinessRuleError):
        Budget(
            Category.ALIMENTACION,
            Decimal("0"),
        )


def test_negative_budget_is_rejected():
    with pytest.raises(BusinessRuleError):
        Budget(
            Category.ALIMENTACION,
            Decimal("-100"),
        )
