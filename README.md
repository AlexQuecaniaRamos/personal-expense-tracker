# Personal Expense Tracker

[![CI](https://github.com/AlexQuecaniaRamos/personal-expense-tracker/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/AlexQuecaniaRamos/personal-expense-tracker/actions/workflows/ci.yml)

A command-line application for managing personal expenses and monthly budgets in Bolivian bolivianos (BOB), developed with Python, SQLite and Clean Architecture.

## Author

- **Name:** Alex Quecania Ramos
- **GitHub:** [AlexQuecaniaRamos](https://github.com/AlexQuecaniaRamos)
- **University:** Universidad Autónoma Tomás Frías
- **Degree:** Systems Engineering
- **Course:** Systems Seminar
- **Project:** Practice 1 - Clean Architecture

## Features

- Define and update monthly budgets by category.
- Register personal expenses.
- List expenses by month and optionally by category.
- Generate monthly summaries with totals, budgets, remaining balances and statuses.
- Display budget alerts without preventing expense registration.
- Support text and JSON output.
- Support SQLite and in-memory repositories.
- Preserve data between executions when using SQLite.

## Business Rules

- Expense amounts must be greater than zero and must not exceed 200 BOB.
- Only the five predefined categories are accepted.
- Future expense dates are not allowed.
- Budgets must be greater than zero and apply to all months until updated.
- The personalized budget alert threshold is 78%.
- Expenses are saved even when the budget is exceeded.
- Expenses can be registered without a defined budget.

### Categories

| Code | Description |
|---|---|
| ALIMENTACION | Food |
| TRANSPORTE | Transportation |
| EDUCACION | Education |
| TECNOLOGIA | Technology |
| ENTRETENIMIENTO | Entertainment |

### Budget Status

| Status | Condition |
|---|---|
| `OK` | Total spending is below 78% of the budget. |
| `CERCA DEL LÍMITE` | Total spending is between 78% and 100% of the budget, inclusive. |
| `EXCEDIDO` | Total spending exceeds 100% of the budget. |
| `SIN PRESUPUESTO` | No budget has been defined for the category. |

## Development Environment

The following versions were used in the local Windows development environment:

| Tool | Version |
|---|---|
| Python | 3.13.15 |
| pip | 26.3 |
| SQLite | 3.50.4 |
| Pytest | 9.2.0 |
| Ruff | 0.17.6 |
| Import Linter | 2.17 |
| Git | 2.56.0.windows.2 |
| Visual Studio Code | 1.149.0 (x64) |
| argparse / sqlite3 | Python standard library |

Python 3.13 is recommended to match the development and CI environments. Exact development dependency versions are recorded in `requirements-dev.txt`. No external database server or web framework is required. Visual Studio Code is optional for running the application.

## Installation

Clone the repository:

```bash
git clone https://github.com/AlexQuecaniaRamos/personal-expense-tracker.git
cd personal-expense-tracker
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate it on Linux or macOS:

```bash
source .venv/bin/activate
```

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

## Usage

Display available commands:

```bash
python main.py --help
```

### 1. Define a monthly budget

```bash
python main.py budget --category ALIMENTACION --amount 500
```

### 2. Register an expense

```bash
python main.py add --amount 150 --category ALIMENTACION --description "Food"
```

The expense date defaults to the current date. An explicit date can be supplied using `--date YYYY-MM-DD`.

### 3. List expenses

List expenses for the current month:

```bash
python main.py list
```

Filter by category:

```bash
python main.py list --category ALIMENTACION
```

List expenses for a specific month:

```bash
python main.py list --month 2026-12
```

### 4. Generate a monthly summary

```bash
python main.py summary
```

### Output formats

```bash
python main.py --format text summary
python main.py --format json summary
```

### Storage options

```bash
python main.py --storage memory summary
python main.py --db data/custom.db summary
```

Global options (`--format`, `--storage`, and `--db`) must be placed before the command.

## Configuration

The application does not require environment variables or external database servers. SQLite is the default storage option, and the default database path is `data/expenses.db`. The database and tables are created automatically when needed.

The default output format is text. JSON is available through the `--format json` option. The in-memory repository is intended for temporary operations and automated testing; its data does not persist between separate command executions.

## Clean Architecture

The application is organized into four layers:

| Layer | Responsibility |
|---|---|
| Domain | Entities, business rules, categories and domain exceptions. |
| Application | Use cases, DTOs and repository interfaces. |
| Interface Adapters | Command-line interface and text/JSON presenters. |
| Infrastructure | SQLite repository, in-memory repository and dependency composition root. |

### Architecture Diagram

```mermaid
flowchart TD
    M[Main] --> I[Infrastructure]
    I --> A[Interface Adapters]
    I --> U[Application]
    I --> D[Domain]
    A --> U
    A --> D
    U --> D
```

Source code dependencies point toward the inner layers. Domain and application code remain independent of database drivers and user interface implementations. The repository interface is defined in the application layer, and concrete implementations are injected through `bootstrap.py`.

## Project Structure

```text
personal-expense-tracker/
├── .github/
│   └── workflows/
│       └── ci.yml
├── expense_tracker/
│   ├── __init__.py
│   ├── domain/
│   │   ├── __init__.py
│   │   ├── entities.py
│   │   ├── exceptions.py
│   │   └── rules.py
│   ├── application/
│   │   ├── __init__.py
│   │   ├── dto.py
│   │   ├── repositories.py
│   │   └── use_cases.py
│   ├── adapters/
│   │   ├── __init__.py
│   │   ├── cli.py
│   │   └── presenters.py
│   └── infrastructure/
│       ├── __init__.py
│       ├── bootstrap.py
│       ├── memory_repository.py
│       └── sqlite_repository.py
├── tests/
│   ├── test_domain.py
│   ├── test_use_cases.py
│   ├── test_sqlite_repository.py
│   ├── test_presenters.py
│   └── test_setup.py
├── docs/
│   └── architecture.md
├── data/
│   └── .gitkeep
├── .gitignore
├── main.py
├── pyproject.toml
├── requirements-dev.txt
└── README.md
```

## Automated Tests

Run the test suite:

```bash
python -m pytest -v
```

The planned suite contains 34 automated tests:

| Test area | Number of tests |
|---|---:|
| Domain entities and rules | 10 |
| Application use cases | 15 |
| SQLite integration | 4 |
| Presenters | 4 |
| Application initialization | 1 |
| **Total** | **34** |

The use case tests use the in-memory repository, while integration tests use temporary SQLite databases to verify persistence without modifying application data.

## Code Quality

Apply formatting:

```bash
ruff format .
```

Check formatting:

```bash
ruff format --check .
```

Run static code analysis:

```bash
ruff check .
```

Automatically fix supported linting issues:

```bash
ruff check . --fix
```

## Architecture Verification

```bash
lint-imports
```

Import Linter uses the layer contract configured in `pyproject.toml` to verify that inner project layers do not depend on outer project layers.

## Continuous Integration

GitHub Actions runs the following checks on pushes and pull requests:

- Install development dependencies.
- Check code formatting with Ruff.
- Run static code analysis with Ruff.
- Verify architecture dependencies with Import Linter.
- Execute automated tests with Pytest.

The workflow configuration is located at `.github/workflows/ci.yml`.

View workflow results on the [GitHub Actions page](https://github.com/AlexQuecaniaRamos/personal-expense-tracker/actions/workflows/ci.yml).

## Documentation and References

- [Python documentation](https://docs.python.org/3/)
- [SQLite documentation](https://www.sqlite.org/docs.html)
- [Pytest documentation](https://docs.pytest.org/)
- [Ruff documentation](https://docs.astral.sh/ruff/)
- [Import Linter documentation](https://import-linter.readthedocs.io/)
- [Git documentation](https://git-scm.com/doc)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [The Clean Architecture - Robert C. Martin](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)

## Project Status

Academic project developed for Systems Seminar, applying Clean Architecture principles through a functional command-line application, persistent storage, automated testing and continuous integration.
