from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, selected_sum

with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"

    path.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(path) == [[7, -1]]

    path.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(path) == [[0]]

    path.write_text("", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Error not detected"

    path.write_text("0 3\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Error not detected"

    path.write_text("1 2\n1\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError as error:
        assert "Line 2" in str(error)
    else:
        assert False, "Error not detected"

    path.write_text("1 2\n1 x\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError as error:
        assert "Line 2" in str(error)
    else:
        assert False, "Error not detected"

    path.write_text("1 1\n1\n2\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Error not detected"

    try:
        read_matrix(Path(directory) / "missing.txt")
    except FileNotFoundError:
        pass
    else:
        assert False, "Error not detected"

print("File reading tests passed")

assert selected_sum([[1, -2, 3], [4, 0, -6]]) == -8
assert selected_sum([[1, 2], [3, 4]]) == 0
assert selected_sum([[-1, -2], [-3, -4]]) == -10
assert selected_sum([[0]]) == 0
assert selected_sum([[-5]]) == -5
assert selected_sum([]) == 0

print("Variant tests passed")
