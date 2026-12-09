def validate_todos(data):
    if type(data) is not list:
        raise ValueError("Data must be a list")

    ids = set()

    for todo in data:
        if type(todo) is not dict:
            raise ValueError("Todo must be a dictionary")

        todo_id = todo.get("id")
        user_id = todo.get("userId")
        title = todo.get("title")
        completed = todo.get("completed")

        if type(todo_id) is not int or todo_id <= 0:
            raise ValueError("Invalid id")

        if type(user_id) is not int or user_id <= 0:
            raise ValueError("Invalid userId")

        if type(title) is not str or title == "":
            raise ValueError("Invalid title")

        if type(completed) is not bool:
            raise ValueError("Invalid completed value")

        if todo_id in ids:
            raise ValueError("Duplicate id")

        ids.add(todo_id)


def completion_counts(todos):
    counts = {}

    for todo in todos:
        user_id = todo["userId"]

        if user_id not in counts:
            counts[user_id] = 0

        if todo["completed"]:
            counts[user_id] += 1

    return counts


def top_users(counts):
    if len(counts) == 0:
        return []

    maximum = max(counts.values())

    if maximum == 0:
        return []

    leaders = []

    for user_id in counts:
        if counts[user_id] == maximum:
            leaders.append(user_id)

    return sorted(leaders)


def select_tasks(todos, user_id, parameter=None):
    selected = []

    for todo in todos:
        if todo["userId"] == user_id:
            if todo["completed"]:
                selected.append(todo)

    return selected
