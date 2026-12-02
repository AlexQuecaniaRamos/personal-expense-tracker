from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from expense_tracker.domain.exceptions import BusinessRuleError
from expense_tracker.domain.rules import MAX_EXPENSE_AMOUNT, Category


@dataclass(frozen=True)
class Expense:
    amount: Decimal
    category: Category
    date: date
    description: str

    def __post_init__(self) -> None:
        if not self.amount.is_finite() or self.amount <= 0:
            raise BusinessRuleError("El monto del gasto debe ser mayor que cero.")

        if self.amount > MAX_EXPENSE_AMOUNT:
            raise BusinessRuleError(
                f"El monto máximo por gasto es {MAX_EXPENSE_AMOUNT} Bs."
            )

        if not isinstance(self.category, Category):
            raise BusinessRuleError("La categoría no es válida.")

        if self.date > date.today():
            raise BusinessRuleError("La fecha del gasto no puede ser futura.")


@dataclass(frozen=True)
class Budget:
    category: Category
    amount: Decimal

    def __post_init__(self) -> None:
        if not self.amount.is_finite() or self.amount <= 0:
            raise BusinessRuleError("El presupuesto debe ser mayor que cero.")

        if not isinstance(self.category, Category):
            raise BusinessRuleError("La categoría no es válida.")
