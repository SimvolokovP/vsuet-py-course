import json
from pathlib import Path
from tempfile import TemporaryDirectory

from analysis import validate_todos, completion_counts, top_users, select_tasks

with open(Path(__file__).with_name("todos.json"), "r", encoding="utf-8") as file:
    todos = json.load(file)

validate_todos(todos)

original_todos = [todo.copy() for todo in todos]

counts = completion_counts(todos)
leaders = top_users(counts)

assert counts == {5: 2, 10: 2}
assert leaders == [5, 10]

leader_todos = []

for todo in todos:
    if todo["userId"] in leaders and todo["completed"]:
        leader_todos.append(todo)

assert [todo["id"] for todo in leader_todos] == [1, 3, 4, 5]

assert completion_counts([]) == {}
assert top_users({}) == []
assert select_tasks([], 5) == []

incomplete_todos = [
    {"id": 1, "userId": 5, "title": "Python", "completed": False}
]

assert completion_counts(incomplete_todos) == {5: 0}
assert top_users(completion_counts(incomplete_todos)) == []
assert select_tasks(incomplete_todos, 5) == []

assert top_users({5: 3, 10: 1}) == [5]
assert top_users({10: 2, 5: 2}) == [5, 10]
assert top_users({5: 0, 10: 0}) == []

print("Basic tests passed")

selected = select_tasks(todos, 5)

assert [todo["id"] for todo in selected] == [1, 5]
assert select_tasks(todos, 99) == []
assert select_tasks(incomplete_todos, 5) == []
assert todos == original_todos

print("Variant tests passed")

invalid_data = [
    {},
    [todos[0], todos[0]],
    [{"id": 1, "title": "Python", "completed": True}],
    [{"id": 1, "userId": 5, "title": "Python", "completed": "false"}],
    [{"id": True, "userId": 5, "title": "Python", "completed": True}]
]

for data in invalid_data:
    try:
        validate_todos(data)
    except ValueError:
        pass
    else:
        assert False, "Error not detected"

print("Validation tests passed")

with TemporaryDirectory() as directory:
    path = Path(directory) / "selected.json"

    with open(path, "w", encoding="utf-8") as file:
        json.dump(selected, file, ensure_ascii=False, indent=4)

    with open(path, "r", encoding="utf-8") as file:
        result = json.load(file)

    assert result == selected

print("JSON tests passed")
