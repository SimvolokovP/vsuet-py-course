import json
from pathlib import Path

from logic import add_record, find_records, set_completed
from logic import delete_record, statistics
from storage import load_records, save_records


def read_integer(message, minimum):
    while True:
        try:
            number = int(input(message))
        except ValueError:
            print("Not an integer")
            continue

        if number < minimum:
            print(f"Number must be at least {minimum}")
        else:
            return number


def read_text(message):
    while True:
        text = input(message).strip()

        if text == "":
            print("Text cannot be empty")
        else:
            return text


def print_records(records):
    if len(records) == 0:
        print("No records")
        return

    for record in sorted(records, key=lambda record: record["id"]):
        if record["completed"]:
            status = "Completed"
        else:
            status = "Not completed"

        print(f"ID: {record['id']}")
        print(f"Title: {record['title']}")
        print(f"Category: {record['category']}")
        print(f"Pages: {record['amount']}")
        print(f"Status: {status}")
        print()


def print_statistics(records):
    stats = statistics(records)

    print(f"Total books: {stats['total']}")
    print(f"Completed: {stats['completed']}")
    print(f"Not completed: {stats['incomplete']}")
    print(f"Total pages: {stats['total_amount']}")

    print("Pages by category:")

    categories = stats["categories"]

    for category in sorted(categories):
        print(f"{category}: {categories[category]}")


def print_menu():
    print("\n===== Reading List =====")
    print("1. Show books")
    print("2. Add book")
    print("3. Find books")
    print("4. Change reading status")
    print("5. Delete book")
    print("6. Show statistics")
    print("7. Save data")
    print("8. Exit")


def save_data(path, records):
    try:
        save_records(path, records)
    except (OSError, ValueError) as error:
        print(f"Save error: {error}")
        return False

    print("Data saved successfully")
    return True


def main():
    path = Path(__file__).with_name("data.json")

    try:
        records = load_records(path)

    except FileNotFoundError:
        records = []
        print("File not found. Starting with an empty list")

    except UnicodeDecodeError:
        print("Invalid file encoding")
        return

    except json.JSONDecodeError as error:
        print(f"Invalid JSON: {error}")
        return

    except ValueError as error:
        print(f"Invalid data: {error}")
        return

    except OSError as error:
        print(f"File access error: {error}")
        return

    while True:
        print_menu()

        choice = input("Select option: ").strip()

        if choice == "1":
            print_records(records)

        elif choice == "2":
            title = read_text("Enter book title: ")
            category = read_text("Enter category: ")
            amount = read_integer("Enter number of pages: ", 0)

            record = add_record(records, title, category, amount)

            print(f"Book added. ID: {record['id']}")

        elif choice == "3":
            query = read_text("Enter search query: ")

            selected = find_records(records, query)

            if len(selected) == 0:
                print("No matching books")
            else:
                print_records(selected)

        elif choice == "4":
            record_id = read_integer("Enter book ID: ", 1)

            while True:
                print("1. Completed")
                print("2. Not completed")

                status = input("Select status: ").strip()

                if status == "1":
                    completed = True
                    break
                elif status == "2":
                    completed = False
                    break
                else:
                    print("Invalid status")

            if set_completed(records, record_id, completed):
                print("Status updated")
            else:
                print("Book not found")

        elif choice == "5":
            record_id = read_integer("Enter book ID: ", 1)

            found = False

            for record in records:
                if record["id"] == record_id:
                    found = True
                    break

            if not found:
                print("Book not found")
                continue

            answer = input("Delete book? (да/нет): ").strip().lower()

            if answer == "да":
                delete_record(records, record_id)
                print("Book deleted")
            else:
                print("Deletion cancelled")

        elif choice == "6":
            print_statistics(records)

        elif choice == "7":
            save_data(path, records)

        elif choice == "8":
            while True:
                answer = input("Save before exit? (да/нет): ").strip().lower()

                if answer == "да":
                    if save_data(path, records):
                        print("Goodbye")
                        return
                    else:
                        break

                elif answer == "нет":
                    print("Goodbye")
                    return

                else:
                    print("Invalid answer")

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
