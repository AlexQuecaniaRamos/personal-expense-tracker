import json
from datetime import date
from decimal import Decimal

from expense_tracker.adapters.presenters import Presenter
from expense_tracker.application.dto import ExpenseOutput


def test_text_presenter():
    presenter = Presenter("text")

    result = presenter.render(
        {
            "category": "ALIMENTACION",
            "amount": Decimal("100"),
        }
    )

    assert "ALIMENTACION" in result
    assert "100" in result


def test_json_presenter():
    presenter = Presenter("json")

    result = presenter.render(
        ExpenseOutput(
            amount=Decimal("150"),
            category="TRANSPORTE",
            date=date(2026, 1, 1),
            description="Test expense",
        )
    )

    data = json.loads(result)

    assert data["amount"] == "150"
    assert data["category"] == "TRANSPORTE"
    assert data["date"] == "2026-01-01"


def test_json_error_presenter():
    presenter = Presenter("json")

    result = presenter.render_error("Monto inválido")

    data = json.loads(result)

    assert data["error"] == "Monto inválido"


def test_text_error_presenter():
    presenter = Presenter("text")

    result = presenter.render_error("Monto inválido")

    assert result == "ERROR: Monto inválido"
