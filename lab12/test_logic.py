from logic import validate_records, add_record, find_records
from logic import set_completed, delete_record, statistics

records = []

validate_records(records)

assert statistics(records) == {
    "total": 0,
    "completed": 0,
    "incomplete": 0,
    "total_amount": 0,
    "categories": {}
}

assert find_records(records, "Мастер") == []
assert set_completed(records, 1, True) == False
assert delete_record(records, 1) == False

print("Empty list tests passed")

add_record(records, " Мастер и Маргарита ", " Классика ", 200)
add_record(records, "Гарри Поттер и философский камень", "Фэнтези", 350)
add_record(records, "Богатый папа, бедный папа", "Бизнес", 180)

assert len(records) == 3
assert records[0]["id"] == 1
assert records[1]["id"] == 2
assert records[2]["id"] == 3

assert records[0]["title"] == "Мастер и Маргарита"
assert records[0]["category"] == "Классика"
assert records[0]["completed"] == False

assert len(find_records(records, "папа")) == 1
assert find_records(records, "История") == []

try:
    find_records(records, " ")
except ValueError:
    pass
else:
    assert False, "Error not detected"

print("Add and search tests passed")

assert set_completed(records, 1, True) == True
assert records[0]["completed"] == True

assert set_completed(records, 1, False) == True
assert records[0]["completed"] == False

assert set_completed(records, 1, True) == True

original_records = [record.copy() for record in records]

assert set_completed(records, 99, True) == False
assert delete_record(records, 99) == False

assert records == original_records

assert statistics(records) == {
    "total": 3,
    "completed": 1,
    "incomplete": 2,
    "total_amount": 730,
    "categories": {
        "Классика": 200,
        "Фэнтези": 350,
        "Бизнес": 180
    }
}

find_records(records, "Гарри")

assert records == original_records

print("Status and statistics tests passed")

assert delete_record(records, 1) == True
assert len(records) == 2
assert records[0]["id"] == 2
assert records[1]["id"] == 3

add_record(records, "Краткая история времени", "Научпоп", 220)

assert records[2]["id"] == 4

print("Delete tests passed")

valid_record = {
    "id": 1,
    "title": "Мастер и Маргарита",
    "category": "Классика",
    "amount": 200,
    "completed": False
}

invalid_data = [
    {},
    [1],
    [valid_record, valid_record.copy()],
    [dict(valid_record, id=True)],
    [dict(valid_record, id=0)],
    [dict(valid_record, title=" ")],
    [dict(valid_record, category="")],
    [dict(valid_record, amount=-1)],
    [dict(valid_record, amount=True)],
    [dict(valid_record, amount=2.5)],
    [dict(valid_record, completed="false")],
    [{"id": 1}]
]

for data in invalid_data:
    try:
        validate_records(data)
    except ValueError:
        pass
    else:
        assert False, "Error not detected"

validate_records([dict(valid_record, amount=0)])
validate_records([dict(valid_record, author="Unknown")])

print("Validation tests passed")
print("All logic tests passed")
