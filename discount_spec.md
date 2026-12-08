# 6-Rule Discount Calculation Specification

Function signature: `calculate_final_price(subtotal: float, is_gold_member: bool = False) -> float`

1. **Negative Subtotal Guard:** Raise `ValueError` if `subtotal < 0`.
2. **No Discount Below 50.0:** Orders strictly less than `50.0` (`subtotal < 50.0`) receive `0%` (`0.00`) discount.
3. **Base Tier (`>= 50.0`):** Orders from `50.0` up to `99.99` (`50.0 <= subtotal < 100.0`) receive a `10%` (`0.10`) discount.
4. **Mid Tier (`>= 100.0`):** Orders from `100.0` up to `499.99` (`100.0 <= subtotal < 500.0`) receive a `20%` (`0.20`) discount.
5. **High Tier (`>= 500.0`):** Orders of `500.0` or more (`subtotal >= 500.0`) receive a `50%` (`0.50`) discount.
6. **Gold Member Bonus:** If `is_gold_member` is `True` and `subtotal >= 50.0`, add an extra `5%` (`0.05`) discount (capped at `55%` / `0.55` maximum total discount), and return the final price rounded to 2 decimal places.