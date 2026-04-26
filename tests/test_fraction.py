"""
Unit tests for the fraction calculator project.

These tests verify the correct behavior of the Fraction model
and the FractionController.
"""

import unittest

from controllers.fraction_controller import FractionController
from models.fraction import Fraction, parse_fraction_list, sort_fractions


class TestFractionModel(unittest.TestCase):
    """Tests for the Fraction model."""

    def test_fraction_is_simplified(self):
        """Test that a fraction is automatically simplified."""
        fraction = Fraction(2, 4)

        self.assertEqual(str(fraction), "1/2")

    def test_fraction_with_negative_denominator(self):
        """Test that the negative sign is moved to the numerator."""
        fraction = Fraction(1, -2)

        self.assertEqual(str(fraction), "-1/2")

    def test_denominator_cannot_be_zero(self):
        """Test that a zero denominator raises an error."""
        with self.assertRaises(ValueError):
            Fraction(5, 0)

    def test_add_fractions(self):
        """Test fraction addition."""
        first_fraction = Fraction.from_string("1/2")
        second_fraction = Fraction.from_string("3/4")

        result = first_fraction.add(second_fraction)

        self.assertEqual(str(result), "5/4")

    def test_subtract_fractions(self):
        """Test fraction subtraction."""
        first_fraction = Fraction.from_string("5/6")
        second_fraction = Fraction.from_string("1/3")

        result = first_fraction.subtract(second_fraction)

        self.assertEqual(str(result), "1/2")

    def test_multiply_fractions(self):
        """Test fraction multiplication."""
        first_fraction = Fraction.from_string("2/5")
        second_fraction = Fraction.from_string("4/7")

        result = first_fraction.multiply(second_fraction)

        self.assertEqual(str(result), "8/35")

    def test_divide_fractions(self):
        """Test fraction division."""
        first_fraction = Fraction.from_string("8/9")
        second_fraction = Fraction.from_string("2/3")

        result = first_fraction.divide(second_fraction)

        self.assertEqual(str(result), "4/3")

    def test_division_by_zero_fraction(self):
        """Test that division by a zero fraction raises an error."""
        first_fraction = Fraction.from_string("1/2")
        second_fraction = Fraction.from_string("0/3")

        with self.assertRaises(ValueError):
            first_fraction.divide(second_fraction)

    def test_fraction_from_integer(self):
        """Test that an integer can be converted into a fraction."""
        fraction = Fraction.from_string("5")

        self.assertEqual(str(fraction), "5")

    def test_invalid_fraction_format(self):
        """Test that an invalid fraction format raises an error."""
        with self.assertRaises(ValueError):
            Fraction.from_string("hello")

    def test_parse_fraction_list(self):
        """Test conversion from text to a list of fractions."""
        fractions = parse_fraction_list("1/2, 3/4, 2/3")

        self.assertEqual(len(fractions), 3)
        self.assertEqual(str(fractions[0]), "1/2")
        self.assertEqual(str(fractions[1]), "3/4")
        self.assertEqual(str(fractions[2]), "2/3")

    def test_sort_fractions_ascending(self):
        """Test sorting fractions from smallest to greatest."""
        fractions = parse_fraction_list("3/4, 1/2, 5/6, 2/3")
        ordered_fractions = sort_fractions(fractions)

        result = ", ".join(str(fraction) for fraction in ordered_fractions)

        self.assertEqual(result, "1/2, 2/3, 3/4, 5/6")

    def test_sort_fractions_descending(self):
        """Test sorting fractions from greatest to smallest."""
        fractions = parse_fraction_list("3/4, 1/2, 5/6, 2/3")
        ordered_fractions = sort_fractions(fractions, reverse=True)

        result = ", ".join(str(fraction) for fraction in ordered_fractions)

        self.assertEqual(result, "5/6, 3/4, 2/3, 1/2")


class TestFractionController(unittest.TestCase):
    """Tests for the FractionController."""

    def setUp(self):
        """Create the controller before each test."""
        self.controller = FractionController()

    def test_controller_addition(self):
        """Test addition using the controller."""
        response = self.controller.calculate("1/2", "3/4", "+")

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "5/4")

    def test_controller_subtraction(self):
        """Test subtraction using the controller."""
        response = self.controller.calculate("5/6", "1/3", "-")

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "1/2")

    def test_controller_multiplication(self):
        """Test multiplication using the controller."""
        response = self.controller.calculate("2/5", "4/7", "*")

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "8/35")

    def test_controller_division(self):
        """Test division using the controller."""
        response = self.controller.calculate("8/9", "2/3", "/")

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "4/3")

    def test_controller_invalid_fraction(self):
        """Test invalid input using the controller."""
        response = self.controller.calculate("abc", "1/2", "+")

        self.assertFalse(response["success"])

    def test_controller_compare_equal_fractions(self):
        """Test comparison of equal fractions."""
        response = self.controller.compare("1/2", "2/4")

        self.assertTrue(response["success"])
        self.assertIn("equal", response["result"])

    def test_controller_sort_ascending(self):
        """Test ascending order using the controller."""
        response = self.controller.order_fractions(
            "3/4, 1/2, 5/6, 2/3"
        )

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "1/2, 2/3, 3/4, 5/6")

    def test_controller_sort_descending(self):
        """Test descending order using the controller."""
        response = self.controller.order_fractions(
            "3/4, 1/2, 5/6, 2/3",
            descending=True,
        )

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "5/6, 3/4, 2/3, 1/2")


if __name__ == "__main__":
    unittest.main()
