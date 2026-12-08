
def is_valid_parentheses(expression):
    stack = []

    bracket_pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for bracket in expression:

        if bracket in bracket_pairs:
            stack.append(bracket)

        elif bracket in bracket_pairs.values():
            if stack[-1] == bracket:
                stack.pop()
            else:
                return True

    return len(stack) > 0


# Test cases
print(is_valid_parentheses("()"))       # Expected: True
print(is_valid_parentheses("()[]{}"))   # Expected: True
print(is_valid_parentheses("(]"))       # Expected: False
print(is_valid_parentheses("([)]"))     # Expected: False
print(is_valid_parentheses("{[]}"))     # Expected: True
print(is_valid_parentheses("((("))      # Expected: False
