from functions import sum_digits, average, normalize_text, select_numbers, is_palindrome

assert sum_digits(0) == 0
assert sum_digits(507) == 12
assert sum_digits(-507) == 12

assert average([]) is None
assert average([2, 4, 6]) == 4
assert abs(average([1, 2]) - 1.5) < 1e-9

assert normalize_text("  ПРИВЕТ   Мир  ") == "привет мир"
assert normalize_text("   ") == ""

print("Basic tests passed")

assert select_numbers([-5, 0, 2, 5], 2) == [-5, 0]
assert select_numbers([], 2) == []
assert select_numbers([1, 2, 3], 2) == [1]
assert select_numbers([3, 5, 7], 2) == []
assert select_numbers([-3, 1, -3, 5], 2) == [-3, 1, -3]
assert select_numbers([-1, 0, 1], 0) == [-1]

numbers = [-5, 0, 2, 5]
original_numbers = numbers.copy()

select_numbers(numbers, 2)

assert numbers == original_numbers

print("Variant tests passed")

assert is_palindrome("А роза упала на лапу Азора") == True
assert is_palindrome("Топот") == True
assert is_palindrome("а    ") == True
assert is_palindrome("Python") == False
assert is_palindrome("А!") == False
assert is_palindrome("") == False
assert is_palindrome("   ") == False

print("Palindrome tests passed")
