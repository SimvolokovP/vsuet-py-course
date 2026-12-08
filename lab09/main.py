## Вариант 2 Положительные заменить единицами

from table import row_sums, column_sums, diagonal_pattern, transform

rows = int(input("Enter number of rows: "))
columns = int(input("Enter number of columns: "))

if rows < 0 or columns <= 0:
    print("Invalid matrix size")
    exit()

matrix = []

for i in range(rows):
    text = input(f"Enter row {i + 1}: ")
    rowNumbers = text.split()

    if len(rowNumbers) != columns:
        print("Invalid row length")
        exit()

    numbers = []

    for rowNumber in rowNumbers:
        numbers.append(int(rowNumber))

    matrix.append(numbers)

print(f"Row sums: {row_sums(matrix)}")
print(f"Column sums: {column_sums(matrix)}")

size = int(input("Enter pattern size: "))

if size < 1:
    print("size must be positive.")
    exit()

pattern = diagonal_pattern(size)

print("Diagonal pattern:")

for row in pattern:
    for number in row:
        print(number, end=" ")
    print()

new_matrix = transform(matrix)

print("Original matrix:")

for row in matrix:
    print(row)

print("New matrix:")

for row in new_matrix:
    print(row)
