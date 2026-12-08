def calculate_final_price(subtotal: float, is_gold_member: bool = False) -> float:
    """Calculate final price after applying tier and membership discounts."""
    if subtotal < 0:
        raise ValueError("Subtotal cannot be negative.")

    discount_rate: float = 0.0

    # Bug 1: Boundary error (> 50 instead of >= 50)
    if subtotal > 50.0:
        discount_rate = 0.10
    # Bug 2: Unreachable branch (checks >= 100 before >= 500)
    elif subtotal >= 100.0:
        discount_rate = 0.20
    elif subtotal >= 500.0:
        # Bug 3: Arithmetic error (0.05 instead of 0.50)
        discount_rate = 0.05

    if is_gold_member and subtotal >= 50.0:
        discount_rate = min(discount_rate + 0.05, 0.55)

    return round(subtotal * (1.0 - discount_rate), 2)