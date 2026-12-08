import csv

def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()

    if len(lines) == 0:
        raise ValueError("File is empty")

    header = lines[0].split()

    if len(header) != 2:
        raise ValueError("Line 1: invalid header")

    try:
        rows = int(header[0])
        columns = int(header[1])
    except ValueError:
        raise ValueError("Line 1: sizes must be integers")

    if rows <= 0 or columns <= 0:
        raise ValueError("Line 1: sizes must be positive")

    if len(lines) != rows + 1:
        raise ValueError("Invalid number of rows")

    matrix = []

    for i in range(1, rows + 1):
        rowNumbers = lines[i].split()

        if len(rowNumbers) != columns:
            raise ValueError(f"Line {i + 1}: invalid row length")

        numbers = []

        for rowNumber in rowNumbers:
            try:
                number = int(rowNumber)
            except ValueError:
                raise ValueError(f"Line {i + 1}: not an integer")

            numbers.append(number)

        matrix.append(numbers)

    return matrix

def selected_sum(matrix):
    total = 0

    for row in matrix:
        for number in row:
            if number < 0:
                total += number

    return total

def export_csv(matrix, path):
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(matrix)