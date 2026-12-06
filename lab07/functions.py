def sum_digits(number):
    number = abs(number)
    total = 0

    while number > 0:
        digit = number % 10
        total += digit
        number = number // 10

    return total


def average(numbers):
    if len(numbers) == 0:
        return None

    total = sum(numbers)
    result = total / len(numbers)

    return result


def normalize_text(text):
    words = text.lower().split()
    normalized_text = " ".join(words)

    return normalized_text

def select_numbers(numbers, threshold):
    selected_numbers = []

    for number in numbers:
        if number < threshold:
            selected_numbers.append(number)

    return selected_numbers

def is_palindrome(text):
    cleaned_text = text.lower().replace(" ", "")

    if len(cleaned_text) == 0:
        return False

    if cleaned_text == cleaned_text[::-1]:
        return True
    else:
        return False