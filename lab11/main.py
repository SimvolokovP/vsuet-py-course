import json
from pathlib import Path

# Вариант 2. Выбор завершённых задач указанного пользователя

from analysis import validate_todos, completion_counts, top_users, select_tasks


def read_positive_integer():
    while True:
        try:
            number = int(input("Enter user ID: "))
        except ValueError:
            print("Not an integer")
            continue

        if number <= 0:
            print("Number must be greater than zero")
        else:
            return number


def main():
    try:
        with open(Path(__file__).with_name("todos.json"), "r", encoding="utf-8") as file:
            todos = json.load(file)

        validate_todos(todos)

        counts = completion_counts(todos)
        leaders = top_users(counts)

        print(f"Completion counts: {counts}")
        print(f"Top users: {leaders}")

        leader_todos = []

        for todo in todos:
            if todo["userId"] in leaders and todo["completed"]:
                leader_todos.append(todo)

        user_id = read_positive_integer()

        selected = select_tasks(todos, user_id)

        print(f"Selected tasks: {selected}")

        with open(Path(__file__).with_name("leaders.json"), "w", encoding="utf-8") as file:
            json.dump(leader_todos, file, ensure_ascii=False, indent=4)

        with open(Path(__file__).with_name("selected.json"), "w", encoding="utf-8") as file:
            json.dump(selected, file, ensure_ascii=False, indent=4)

        print("Results saved successfully")

    except FileNotFoundError:
        print("File not found")

    except UnicodeDecodeError:
        print("Invalid file encoding")

    except json.JSONDecodeError as error:
        print(f"Invalid JSON: {error}")

    except ValueError as error:
        print(f"Invalid data: {error}")

    except OSError as error:
        print(f"File access error: {error}")


if __name__ == "__main__":
    main()
