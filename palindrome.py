# AI's refactored Python code
def is_palindrome(text: str) -> bool:
    """Check whether a string is a palindrome."""

    left = 0
    right = len(text) - 1

    while left < right:
        if text[left] != text[right]:
            return False

        left += 1
        right -= 1

    return True


word = "radar"
result = is_palindrome(word)

print(f"Palindrome = {result}")