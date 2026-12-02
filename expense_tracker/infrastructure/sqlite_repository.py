import sqlite3
from contextlib import contextmanager
from datetime import date
from decimal import Decimal
from pathlib import Path

from expense_tracker.application.repositories import ExpenseRepository
from expense_tracker.domain.entities import Budget, Expense
from expense_tracker.domain.rules import Category


class SQLiteRepository(ExpenseRepository):
    def __init__(self, database_path: str | Path):
        self.database_path = Path(database_path)

        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        self._initialize()

    @contextmanager
    def _connect(self):
        connection = sqlite3.connect(self.database_path)

        try:
            with connection:
                yield connection
        finally:
            connection.close()

    def _initialize(self) -> None:
        with self._connect() as connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS budgets (
                    category TEXT PRIMARY KEY,
                    amount TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    amount TEXT NOT NULL,
                    category TEXT NOT NULL,
                    date TEXT NOT NULL,
                    description TEXT NOT NULL
                );

                CREATE INDEX IF NOT EXISTS idx_expenses_date
                ON expenses(date, category);
                """
            )

    def save_budget(self, budget: Budget) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO budgets (category, amount)
                VALUES (?, ?)
                ON CONFLICT(category)
                DO UPDATE SET amount = excluded.amount
                """,
                (
                    budget.category.value,
                    str(budget.amount),
                ),
            )

    def get_budget(self, category: Category) -> Budget | None:
        with self._connect() as connection:
            row = connection.execute(
                """
                SELECT category, amount
                FROM budgets
                WHERE category = ?
                """,
                (category.value,),
            ).fetchone()

        if row is None:
            return None

        return Budget(
            category=Category(row[0]),
            amount=Decimal(row[1]),
        )

    def save_expense(self, expense: Expense) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO expenses (
                    amount, category, date, description
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    str(expense.amount),
                    expense.category.value,
                    expense.date.isoformat(),
                    expense.description,
                ),
            )

    def list_expenses(
        self,
        month: str,
        category: Category | None = None,
    ) -> list[Expense]:
        query = """
            SELECT amount, category, date, description
            FROM expenses
            WHERE substr(date, 1, 7) = ?
        """

        parameters = [month]

        if category is not None:
            query += " AND category = ?"
            parameters.append(category.value)

        query += " ORDER BY date, id"

        with self._connect() as connection:
            rows = connection.execute(
                query,
                parameters,
            ).fetchall()

        return [
            Expense(
                amount=Decimal(row[0]),
                category=Category(row[1]),
                date=date.fromisoformat(row[2]),
                description=row[3],
            )
            for row in rows
        ]
