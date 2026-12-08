MIN_BASE_SUBTOTAL: float = 50.0
MIN_MID_SUBTOTAL: float = 100.0
MIN_HIGH_SUBTOTAL: float = 500.0

BASE_DISCOUNT_RATE: float = 0.10
MID_DISCOUNT_RATE: float = 0.20
HIGH_DISCOUNT_RATE: float = 0.50
GOLD_BONUS_RATE: float = 0.05
MAX_DISCOUNT_RATE: float = 0.55


def calculate_final_price(subtotal: float, is_gold_member: bool = False) -> float:
    """Calculate final price after applying spec-compliant tier and gold discounts."""
    if subtotal < 0.0:
        raise ValueError("Subtotal cannot be negative.")

    discount_rate: float = 0.0

    if subtotal >= MIN_HIGH_SUBTOTAL:
        discount_rate = HIGH_DISCOUNT_RATE
    elif subtotal >= MIN_MID_SUBTOTAL:
        discount_rate = MID_DISCOUNT_RATE
    elif subtotal >= MIN_BASE_SUBTOTAL:
        discount_rate = BASE_DISCOUNT_RATE

    if is_gold_member and subtotal >= MIN_BASE_SUBTOTAL:
        discount_rate = min(discount_rate + GOLD_BONUS_RATE, MAX_DISCOUNT_RATE)

    return round(subtotal * (1.0 - discount_rate), 2)