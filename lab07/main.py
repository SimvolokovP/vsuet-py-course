from functions import sum_digits, average, normalize_text, select_numbers

number = int(input("Enter number: "))

result = sum_digits(number)

print(f"Sum of digits: {result}")

text = input("Enter numbers: ")
rowNumbers = text.split()

numbers = []

for rowNumber in rowNumbers:
    numbers.append(int(rowNumber))

result = average(numbers)

if result is None:
    print("Нет данных")
else:
    print(f"Average: {result:.2f}")

text = input("Enter text: ")

result = normalize_text(text)

print(f"Normalized text: {result}")

threshold = int(input("Enter threshold: "))

if threshold < 0:
    print("threshold cannot be negative.")
    exit()

selected_numbers = select_numbers(numbers, threshold)

print(f"Selected numbers: {selected_numbers}")
