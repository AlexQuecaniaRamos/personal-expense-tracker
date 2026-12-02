from main import main


def test_application_starts(capsys):
    main()

    output = capsys.readouterr().out

    assert "PERSONAL EXPENSE TRACKER" in output
