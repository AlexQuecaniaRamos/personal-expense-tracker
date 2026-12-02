# Personal Expense Tracker

A personal expense management application built
with Python and Clean Architecture.

## Author

- Name: ALEX VLADIMIR QUECAÑA
- University: Universidad Autónoma Tomás Frías
- Degree: Systems Engineering
- Course: Systems Seminar

## Technologies

- Python 3.13
- SQLite
- Pytest
- Ruff
- Import Linter
- GitHub Actions

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

## Run the application

```bash
python main.py
```

## Run tests

```bash
pytest -v
```

## Code quality

```bash
ruff format .
ruff format --check .
ruff check .
```

## Architecture verification

```bash
lint-imports
```

## Architecture

The project follows four Clean Architecture layers:

- Domain
- Application
- Interface Adapters
- Infrastructure

## Project status

Initial project setup.