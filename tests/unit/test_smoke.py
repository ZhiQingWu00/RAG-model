from src.app import greet, main


def test_greet_default() -> None:
    assert greet() == "Hello, RAG+Agent!"


def test_main_runs(capsys) -> None:
    code = main()
    out = capsys.readouterr().out
    assert code == 0
    assert "Hello, RAG+Agent!" in out
