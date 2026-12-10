def validate_records(records):
    if type(records) is not list:
        raise ValueError("Data must be a list")

    ids = set()

    for record in records:
        if type(record) is not dict:
            raise ValueError("Record must be a dictionary")

        record_id = record.get("id")
        title = record.get("title")
        category = record.get("category")
        amount = record.get("amount")
        completed = record.get("completed")

        if type(record_id) is not int or record_id <= 0:
            raise ValueError("Invalid id")

        if type(title) is not str or title.strip() == "":
            raise ValueError("Invalid title")

        if type(category) is not str or category.strip() == "":
            raise ValueError("Invalid category")

        if type(amount) is not int or amount < 0:
            raise ValueError("Invalid amount")

        if type(completed) is not bool:
            raise ValueError("Invalid completed value")

        if record_id in ids:
            raise ValueError("Duplicate id")

        ids.add(record_id)


def add_record(records, title, category, amount):
    record_id = 1

    if len(records) > 0:
        ids = []

        for record in records:
            ids.append(record["id"])

        record_id = max(ids) + 1

    record = {
        "id": record_id,
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False
    }

    validate_records([record])

    records.append(record)

    return record


def find_records(records, query):
    query = query.strip().lower()

    if query == "":
        raise ValueError("Search query cannot be empty")

    selected = []

    for record in records:
        if query in record["title"].lower():
            selected.append(record)

    return selected


def set_completed(records, record_id, completed):
    if type(completed) is not bool:
        raise ValueError("Invalid completed value")

    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True

    return False


def delete_record(records, record_id):
    for i, record in enumerate(records):
        if record["id"] == record_id:
            records.pop(i)
            return True

    return False


def statistics(records):
    total = len(records)
    completed = 0
    total_amount = 0
    categories = {}

    for record in records:
        if record["completed"]:
            completed += 1

        amount = record["amount"]
        category = record["category"].strip()

        total_amount += amount

        categories[category] = categories.get(category, 0) + amount

    return {
        "total": total,
        "completed": completed,
        "incomplete": total - completed,
        "total_amount": total_amount,
        "categories": categories
    }
