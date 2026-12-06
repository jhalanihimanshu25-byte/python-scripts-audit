# AI's refactored Python code
def find_largest(arr: list[int]) -> int:
    """Return the largest element in a list."""

    if not arr:
        raise ValueError("List cannot be empty.")

    max_val = arr[0]

    for num in arr[1:]:
        if num > max_val:
            max_val = num

    return max_val


numbers = [12, 45, 7, 89, 23]
result = find_largest(numbers)

print(f"Largest = {result}")