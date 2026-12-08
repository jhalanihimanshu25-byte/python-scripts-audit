def is_valid_parentheses(expression: str) -> bool:
    """Return True if all brackets in expression are balanced and properly nested."""
    stack: list[str] = []
    bracket_pairs: dict[str, str] = {
        ")": "(",
        "}": "{",
        "]": "[",
    }

    for bracket in expression:
        if bracket in bracket_pairs.values():
            stack.append(bracket)
        elif bracket in bracket_pairs:
            if not stack or stack[-1] != bracket_pairs[bracket]:
                return False
            stack.pop()

    return len(stack) == 0


# Test cases
print(is_valid_parentheses("()"))        # Expected: True
print(is_valid_parentheses("()[]{}"))    # Expected: True
print(is_valid_parentheses("(]"))        # Expected: False
print(is_valid_parentheses("([)]"))      # Expected: False
print(is_valid_parentheses("{[]}"))      # Expected: True
print(is_valid_parentheses("((("))       # Expected: False