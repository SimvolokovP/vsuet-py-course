from collections_lab import word_counts, common_topics, all_topics
from collections_lab import totals_by_category, titles_in_category, sorted_totals

assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert word_counts("") == {}

first = ["python", "sql", "python"]
second = ["sql", "git"]

assert common_topics(first, second) == ["sql"]
assert all_topics(first, second) == ["git", "python", "sql"]

assert common_topics(first, []) == []
assert all_topics(first, []) == ["python", "sql"]

print("Basic tests passed")

records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3}
]

original_records = [record.copy() for record in records]

assert totals_by_category(records) == {"основное": 7, "дополнительное": 2}
assert titles_in_category(records, "основное") == ["A", "C"]
assert titles_in_category(records, "нет") == []
assert totals_by_category([]) == {}
assert titles_in_category([], "основное") == []

assert sorted_totals(records) == [("основное", 7), ("дополнительное", 2)]

assert records == original_records

books = [
    {"title": "Python Basics", "category": "Programming", "amount": 5},
    {"title": "Learning Java", "category": "Programming", "amount": 3},
    {"title": "Algebra", "category": "Mathematics", "amount": 4},
    {"title": "Geometry", "category": "Mathematics", "amount": 2},
    {"title": "World History", "category": "History", "amount": 6}
]

original_books = [book.copy() for book in books]

assert totals_by_category(books) == {
    "Programming": 8,
    "Mathematics": 6,
    "History": 6
}

assert titles_in_category(books, "Programming") == [
    "Python Basics", "Learning Java"
]

assert titles_in_category(books, "Physics") == []

assert sorted_totals(books) == [
    ("Programming", 8),
    ("History", 6),
    ("Mathematics", 6)
]

assert books == original_books

print("Variant tests passed")
