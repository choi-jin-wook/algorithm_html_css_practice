def factorial_iterative(n):
    result = 1
    for i in range(1, 1 + n):
        result *= i
    return result


def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


print("recursive = ", factorial_recursive(5))
print("iterative = ", factorial_iterative(5))