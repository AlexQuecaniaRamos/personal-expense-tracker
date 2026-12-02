import argparse
from datetime import date
from decimal import Decimal, InvalidOperation

from expense_tracker.adapters.presenters import Presenter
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
from expense_tracker.domain.rules import Category

AUTHOR_NAME = "TU NOMBRE COMPLETO"


def build_parser():
    parser = argparse.ArgumentParser(
        description=f"Personal Expense Tracker - {AUTHOR_NAME}"
    )

    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Formato de salida.",
    )

    parser.add_argument(
        "--storage",
        choices=["sqlite", "memory"],
        default="sqlite",
        help="Tipo de almacenamiento.",
    )

    parser.add_argument(
        "--db",
        default="data/expenses.db",
        help="Ruta de la base de datos.",
    )

    commands = parser.add_subparsers(
        dest="command",
        required=True,
    )

    categories = ", ".join(category.value for category in Category)

    budget = commands.add_parser(
        "budget",
        help="Definir presupuesto.",
    )

    budget.add_argument(
        "--category",
        required=True,
        help=categories,
    )
    budget.add_argument("--amount", required=True)

    expense = commands.add_parser(
        "add",
        help="Registrar gasto.",
    )

    expense.add_argument("--amount", required=True)
    expense.add_argument(
        "--category",
        required=True,
        help=categories,
    )
    expense.add_argument(
        "--date",
        default=date.today().isoformat(),
    )
    expense.add_argument(
        "--description",
        default="",
    )

    listing = commands.add_parser(
        "list",
        help="Listar gastos.",
    )

    listing.add_argument(
        "--month",
        default=date.today().isoformat()[:7],
    )
    listing.add_argument("--category")

    summary = commands.add_parser(
        "summary",
        help="Mostrar resumen mensual.",
    )

    summary.add_argument(
        "--month",
        default=date.today().isoformat()[:7],
    )

    return parser


def parse_amount(value: str) -> Decimal:
    try:
        return Decimal(value)
    except InvalidOperation as exc:
        raise BusinessRuleError("El monto debe ser un valor numérico.") from exc


def parse_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise BusinessRuleError("La fecha debe tener el formato AAAA-MM-DD.") from exc


class CLI:
    def __init__(
        self,
        define_budget: DefineBudget,
        register_expense: RegisterExpense,
        list_expenses: ListExpenses,
        monthly_summary: MonthlySummary,
        presenter: Presenter,
    ):
        self.define_budget = define_budget
        self.register_expense = register_expense
        self.list_expenses = list_expenses
        self.monthly_summary = monthly_summary
        self.presenter = presenter

    def run(self, args) -> int:
        try:
            if args.command == "budget":
                result = self.define_budget.execute(
                    DefineBudgetInput(
                        category=args.category,
                        amount=parse_amount(args.amount),
                    )
                )

            elif args.command == "add":
                result = self.register_expense.execute(
                    RegisterExpenseInput(
                        amount=parse_amount(args.amount),
                        category=args.category,
                        date=parse_date(args.date),
                        description=args.description,
                    )
                )

            elif args.command == "list":
                result = self.list_expenses.execute(
                    ListExpensesInput(
                        month=args.month,
                        category=args.category,
                    )
                )

            else:
                result = self.monthly_summary.execute(
                    MonthlySummaryInput(
                        month=args.month,
                    )
                )

            output = {
                "system": "Personal Expense Tracker",
                "author": "Alex Vladimir Quecaña Ramos",
                "result": result,
            }

            print(self.presenter.render(output))

            return 0

        except BusinessRuleError as exc:
            print(self.presenter.render_error(str(exc)))

            return 1
