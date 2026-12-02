from expense_tracker.adapters.cli import CLI, build_parser
from expense_tracker.adapters.presenters import Presenter
from expense_tracker.application.use_cases import (
    DefineBudget,
    ListExpenses,
    MonthlySummary,
    RegisterExpense,
)
from expense_tracker.infrastructure.memory_repository import (
    InMemoryRepository,
)
from expense_tracker.infrastructure.sqlite_repository import (
    SQLiteRepository,
)


def run_application(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.storage == "memory":
        repository = InMemoryRepository()
    else:
        repository = SQLiteRepository(args.db)

    presenter = Presenter(args.format)

    cli = CLI(
        define_budget=DefineBudget(repository),
        register_expense=RegisterExpense(repository),
        list_expenses=ListExpenses(repository),
        monthly_summary=MonthlySummary(repository),
        presenter=presenter,
    )

    return cli.run(args)
