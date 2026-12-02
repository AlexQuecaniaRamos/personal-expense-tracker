from expense_tracker.infrastructure.bootstrap import run_application


def main(argv=None) -> int:
    return run_application(argv)


if __name__ == "__main__":
    raise SystemExit(main())
