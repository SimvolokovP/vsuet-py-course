import json
from pathlib import Path
from tempfile import TemporaryDirectory

from storage import load_records, save_records

records = [
    {
        "id": 1,
        "title": "Мастер и Маргарита",
        "category": "Классика",
        "amount": 200,
        "completed": True
    },
    {
        "id": 2,
        "title": "Гарри Поттер и философский камень",
        "category": "Фэнтези",
        "amount": 350,
        "completed": False
    },
    {
        "id": 3,
        "title": "Богатый папа, бедный папа",
        "category": "Бизнес",
        "amount": 180,
        "completed": True
    },
    {
        "id": 4,
        "title": "Краткая история времени",
        "category": "Научпоп",
        "amount": 220,
        "completed": False
    },
    {
        "id": 5,
        "title": "Сказки Пушкина",
        "category": "Сказки",
        "amount": 400,
        "completed": True
    }
]

with TemporaryDirectory() as directory:
    path = Path(directory) / "data.json"

    save_records(path, records)

    assert load_records(path) == records

    save_records(path, [])

    assert load_records(path) == []

    print("Save and load tests passed")

    try:
        load_records(Path(directory) / "missing.json")
    except FileNotFoundError:
        pass
    else:
        assert False, "Error not detected"

    path.write_text("{", encoding="utf-8")

    original_text = path.read_text(encoding="utf-8")

    try:
        load_records(path)
    except json.JSONDecodeError:
        pass
    else:
        assert False, "Error not detected"

    assert path.read_text(encoding="utf-8") == original_text

    path.write_text("{}", encoding="utf-8")

    try:
        load_records(path)
    except ValueError:
        pass
    else:
        assert False, "Error not detected"

    path.write_text(
        json.dumps([records[0], records[0]]),
        encoding="utf-8"
    )

    try:
        load_records(path)
    except ValueError:
        pass
    else:
        assert False, "Error not detected"

    path.write_bytes(b"\xff\xfe")

    try:
        load_records(path)
    except UnicodeDecodeError:
        pass
    else:
        assert False, "Error not detected"

    print("Invalid file tests passed")

    save_records(path, records)

    try:
        save_records(path, [{}])
    except ValueError:
        pass
    else:
        assert False, "Error not detected"

    assert load_records(path) == records

    try:
        save_records(Path(directory), records)
    except OSError:
        pass
    else:
        assert False, "Error not detected"

    print("Save error tests passed")

print("All storage tests passed")
