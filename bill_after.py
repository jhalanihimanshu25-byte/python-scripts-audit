
DISCOUNT_RATE: float = 0.15
GST_RATE: float = 0.18


def calculate_final_price(original_price: float) -> float:
    """Calculate the final price after discount and GST."""
    discounted_price: float = original_price * (1 - DISCOUNT_RATE)
    final_price: float = discounted_price * (1 + GST_RATE)

    return final_price


# Example usage
item_price: float = 1000.0

final_price: float = calculate_final_price(item_price)

print(f"Original Price: ₹{item_price:.2f}")
print(f"Discount: {DISCOUNT_RATE * 100:.0f}%")
print(f"GST: {GST_RATE * 100:.0f}%")
print(f"Final Price: ₹{final_price:.2f}")
