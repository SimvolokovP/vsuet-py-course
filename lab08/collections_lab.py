def word_counts(text):
    words = text.lower().split()
    counts = {}

    for word in words:
        word = word.strip(".,!?;:")

        if word == "":
            continue

        counts[word] = counts.get(word, 0) + 1

    return counts


def print_word_counts(counts):
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


def common_topics(first, second):
    common = set(first) & set(second)

    return sorted(common)


def all_topics(first, second):
    topics = set(first) | set(second)

    return sorted(topics)


def totals_by_category(records):
    totals = {}

    for record in records:
        category = record["category"]
        amount = record["amount"]

        totals[category] = totals.get(category, 0) + amount

    return totals


def titles_in_category(records, category):
    titles = []

    for record in records:
        if record["category"] == category:
            titles.append(record["title"])

    return titles


def sorted_totals(records):
    totals = totals_by_category(records)

    return sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))


if __name__ == "__main__":
    text = input("Enter text: ")

    counts = word_counts(text)

    print(f"Word counts: {counts}")
    print("Words in alphabetical order:")

    print_word_counts(counts)


    first = input("Enter first topics: ").split()
    second = input("Enter second topics: ").split()

    print(f"Common topics: {common_topics(first, second)}")
    print(f"All topics: {all_topics(first, second)}")


    record = {
        "title": "Python",
        "hours": 5
    }

    record["hours"] = 10
    record["completed"] = False

    print(f"Record: {record}")

    pair = (record["title"], record["hours"])

    title, hours = pair

    print(f"Title: {title}")
    print(f"Hours: {hours}")


    records = [
        {"title": "A", "category": "основное", "amount": 4},
        {"title": "B", "category": "дополнительное", "amount": 2},
        {"title": "C", "category": "основное", "amount": 3}
    ]

    books = [
        {"title": "Python Basics", "category": "Programming", "amount": 5},
        {"title": "Learning Java", "category": "Programming", "amount": 3},
        {"title": "Algebra", "category": "Mathematics", "amount": 4},
        {"title": "Geometry", "category": "Mathematics", "amount": 2},
        {"title": "World History", "category": "History", "amount": 6}
    ]

    print(f"Control totals: {totals_by_category(records)}")

    totals = totals_by_category(books)

    print("Book totals by category:")

    for category in sorted(totals):
        print(f"{category}: {totals[category]}")

    category = input("Enter category: ")

    titles = titles_in_category(books, category)

    print(f"Titles: {titles}")

    print(f"Sorted totals: {sorted_totals(books)}")
