# AI's refactored Python code
def factorial(n: int) -> int:
    """Calculate the factorial of a non-negative integer."""

    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    fact = 1

    for i in range(1, n + 1):
        fact *= i

    return fact


number = 5
result = factorial(number)

print(f"Factorial = {result}")