
import unittest
from discount_buggy import calculate_final_price


class TestCalculateFinalPrice(unittest.TestCase):
    """Test cases for the calculate_final_price function."""

    def test_negative_subtotal_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_final_price(-10.0)

    def test_subtotal_below_50_has_no_discount(self):
        self.assertEqual(calculate_final_price(40.0), 40.0)

    def test_subtotal_exactly_50(self):
        self.assertEqual(calculate_final_price(50.0), 50.0)

    def test_subtotal_exactly_100(self):
        self.assertEqual(calculate_final_price(100.0), 90.0)

    def test_subtotal_exactly_500(self):
        self.assertEqual(calculate_final_price(500.0), 450.0)

    def test_gold_member_bonus_at_50(self):
        self.assertEqual(
            calculate_final_price(50.0, is_gold_member=True),
            47.5
        )

    def test_gold_member_bonus_at_100(self):
        self.assertEqual(
            calculate_final_price(100.0, is_gold_member=True),
            85.0
        )

    def test_gold_member_bonus_at_500(self):
        self.assertEqual(
            calculate_final_price(500.0, is_gold_member=True),
            425.0
        )

    def test_gold_member_below_50_gets_no_bonus(self):
        self.assertEqual(
            calculate_final_price(40.0, is_gold_member=True),
            40.0
        )


if __name__ == "__main__":
    unittest.main()
