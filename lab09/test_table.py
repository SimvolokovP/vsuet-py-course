from table import row_sums, column_sums, diagonal_pattern, transform

matrix = [[1, 2, 3], [4, 5, 6]]

assert row_sums(matrix) == [6, 15]
assert column_sums(matrix) == [5, 7, 9]

assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]

matrix = [[1], [-1], [0]]

assert row_sums(matrix) == [1, -1, 0]
assert column_sums(matrix) == [0]

assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

assert diagonal_pattern(3) == [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0]
]

print("Basic tests passed")

matrix = [[-2, 0, 3], [4, -5, 6]]
original_matrix = [row.copy() for row in matrix]

result = transform(matrix)

assert result == [[-2, 0, 1], [1, -5, 1]]
assert matrix == original_matrix

result[0][0] = 100

assert matrix == original_matrix

assert transform([[2, 5], [7, 9]]) == [[1, 1], [1, 1]]
assert transform([[-3, -5], [-1, 0]]) == [[-3, -5], [-1, 0]]

print("Variant tests passed")
