## Вариант 2 Отрицательные элементы

from pathlib import Path

from files_lab import read_matrix, selected_sum, export_csv
from table import row_sums, column_sums


def read_positive_integer():
    while True:
        try:
            number = int(input("Enter positive integer: "))
        except ValueError:
            print("Not an integer")
            continue

        if number <= 0:
            print("Number must be greater than zero")
        else:
            return number


size = read_positive_integer()

print(f"Size: {size}")

try:
    matrix = read_matrix(Path(__file__).with_name("matrix.txt"))

    print(f"Matrix: {matrix}")

    rows = row_sums(matrix)
    columns = column_sums(matrix)
    result = selected_sum(matrix)

    print(f"Row sums: {rows}")
    print(f"Column sums: {columns}")
    print(f"Variant result: {result}")

    row_text = " ".join(map(str, rows))
    column_text = " ".join(map(str, columns))

    with open(Path(__file__).with_name("report.txt"), "w", encoding="utf-8") as file:
        file.write(f"Row sums: {row_text}\n")
        file.write(f"Column sums: {column_text}\n")
        file.write(f"Variant result: {result}\n")

    print("Report saved successfully")
    
    export_csv(matrix, Path(__file__).with_name("matrix.csv"))

    print("CSV saved successfully")

except FileNotFoundError:
    print("File not found")

except UnicodeDecodeError:
    print("Invalid file encoding")

except ValueError as error:
    print(f"Invalid format: {error}")

except OSError as error:
    print(f"File access error: {error}")
