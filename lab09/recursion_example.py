def factorial(number):
    if number == 0:
        return 1

    return number * factorial(number - 1)


def factorial_iterative(number):
    result = 1

    for i in range(1, number + 1):
        result *= i

    return result


assert factorial(0) == 1
assert factorial(5) == 120

for number in range(21):
    recursive_result = factorial(number)
    iterative_result = factorial_iterative(number)

    assert recursive_result == iterative_result

    print(f"{number}! = {recursive_result}")

print("All tests passed")
