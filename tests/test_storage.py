from storage import Storage


def test_read_missing_file():
    result = Storage().read_json("файл_которого_нет_xyz.json")
    assert result == []
    # Отказоустойчивость — должен вернуть [] а не упасть с FileNotFoundError.


def test_save_and_read(tmp_path):
    # tmp_path — фикстура pytest. Создаёт временную папку, удаляет после теста.
    path = str(tmp_path / "test_logs.json")
    s = Storage()

    s.save_json({"author": "test", "importance": "Низкая"}, path)
    logs = s.read_json(path)

    assert len(logs) == 1
    assert logs[0]["author"] == "test"
    assert logs[0]["importance"] == "Низкая"


def test_save_appends(tmp_path):
    path = str(tmp_path / "test_logs.json")
    s = Storage()

    s.save_json({"author": "первый"}, path)
    s.save_json({"author": "второй"}, path)

    assert len(Storage().read_json(path)) == 2
    # Проверяем что save_json дописывает, а не перезаписывает.