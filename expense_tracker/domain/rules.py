from decimal import Decimal
from enum import StrEnum

ALERT_THRESHOLD = Decimal("0.78")
MAX_EXPENSE_AMOUNT = Decimal("200.00")


class Category(StrEnum):
    ALIMENTACION = "ALIMENTACION"
    TRANSPORTE = "TRANSPORTE"
    EDUCACION = "EDUCACION"
    TECNOLOGIA = "TECNOLOGIA"
    ENTRETENIMIENTO = "ENTRETENIMIENTO"


class BudgetStatus(StrEnum):
    OK = "OK"
    NEAR_LIMIT = "CERCA DEL LÍMITE"
    EXCEEDED = "EXCEDIDO"
    NO_BUDGET = "SIN PRESUPUESTO"


def calculate_status(
    total: Decimal,
    budget: Decimal | None,
) -> BudgetStatus:
    if budget is None:
        return BudgetStatus.NO_BUDGET

    if total > budget:
        return BudgetStatus.EXCEEDED

    if total >= budget * ALERT_THRESHOLD:
        return BudgetStatus.NEAR_LIMIT

    return BudgetStatus.OK
