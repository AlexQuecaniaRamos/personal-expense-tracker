import pytest

from main import main


def test_application_help(capsys):
    with pytest.raises(SystemExit) as error:
        main(["--help"])

    output = capsys.readouterr().out

    assert error.value.code == 0
    assert "Personal Expense Tracker" in output
