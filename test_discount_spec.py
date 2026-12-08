
import unittest

from discount_calculator import calculate_final_price


class TestCalculateFinalPrice(unittest.TestCase):
    """Test the final price calculation against the six business rules."""

    def test_negative_subtotal_raises_value_error(self):
        """Negative subtotals must raise ValueError."""
        with self.assertRaises(ValueError):
            calculate_final_price(-10.0, False)

    def test_subtotal_below_50_has_no_discount(self):
        """Orders below 50 receive no discount."""
        self.assertEqual(calculate_final_price(49.99, False), 49.99)

    def test_exact_boundary_50_receives_10_percent_discount(self):
        """Orders of exactly 50 receive a 10 percent discount."""
        self.assertEqual(calculate_final_price(50.0, False), 45.00)

    def test_subtotal_200_receives_20_percent_discount(self):
        """Orders of 200 receive a 20 percent discount."""
        self.assertEqual(calculate_final_price(200.0, False), 160.00)

    def test_subtotal_600_receives_50_percent_discount(self):
        """Orders of 600 receive a 50 percent discount."""
        self.assertEqual(calculate_final_price(600.0, False), 300.00)

    def test_gold_member_receives_extra_5_percent_discount(self):
        """Gold members receive an additional 5 percent discount."""
        self.assertEqual(calculate_final_price(200.0, True), 150.00)

    def test_gold_member_below_50_receives_no_discount(self):
        """Gold members below 50 do not receive a discount."""
        self.assertEqual(calculate_final_price(40.0, True), 40.00)

    def test_gold_member_receives_maximum_55_percent_discount(self):
        """Gold members receive a maximum discount of 55 percent."""
        self.assertEqual(calculate_final_price(600.0, True), 270.00)


if __name__ == "__main__":
    unittest.main()
