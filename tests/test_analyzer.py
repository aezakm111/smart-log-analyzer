from message import Message
from analyzer import Analyzer


def test_count_words():
    msg = Message("привет мир сегодня", "test")
    assert Analyzer().count_words(msg.text) == 3


def test_count_chars():
    msg = Message("  привет  ", "test")
    assert Analyzer().count_chars(msg.text) == 6


def test_find_triggers_exact():
    msg = Message("есть ошибка в коде", "test")
    assert "ошибка" in Analyzer().find_triggers(msg.text)


def test_find_triggers_fuzzy():
    msg = Message("есть ашибка в коде", "test")
    assert "ошибка" in Analyzer().find_triggers(msg.text)
    # Ключевой тест rapidfuzz — опечатка должна находиться.
    # Если вернуть старый точный поиск — этот тест сразу упадёт.


def test_find_triggers_case():
    msg = Message("КРИТИЧНО система упала", "test")
    assert "критично" in Analyzer().find_triggers(msg.text)


def test_find_triggers_empty():
    msg = Message("привет как дела сегодня", "test")
    assert Analyzer().find_triggers(msg.text) == []


def test_importance_high():
    msg = Message("критично ошибка система", "test")
    assert Analyzer().analyze(msg)["importance"] == "Высокая"


def test_importance_low():
    msg = Message("привет как дела", "test")
    assert Analyzer().analyze(msg)["importance"] == "Низкая"


def test_analyze_returns_all_keys():
    msg = Message("тест сообщение", "автор")
    result = Analyzer().analyze(msg)
    expected_keys = {"words", "chars", "triggers", "importance", "message", "author", "date"}
    assert expected_keys == set(result.keys())
    # Если кто-то переименует ключ в analyze() — тест поймает сразу.