def row_sums(matrix):
    totals = []

    for row in matrix:
        totals.append(sum(row))

    return totals


def column_sums(matrix):
    if len(matrix) == 0:
        return []

    totals = []

    for column in range(len(matrix[0])):
        total = 0

        for row in range(len(matrix)):
            total += matrix[row][column]

        totals.append(total)

    return totals


def diagonal_pattern(size):
    matrix = []

    for row in range(size):
        numbers = []

        for column in range(size):
            if row == column:
                numbers.append(0)
            elif row < column:
                numbers.append(1)
            elif row > column:
                numbers.append(2)

        matrix.append(numbers)

    return matrix


def transform(matrix):
    new_matrix = []

    for row in matrix:
        numbers = []

        for number in row:
            if number > 0:
                numbers.append(1)
            else:
                numbers.append(number)

        new_matrix.append(numbers)

    return new_matrix
