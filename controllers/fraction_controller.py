"""
Fraction controller.

This module connects the user interface with the fraction model.
It receives text input from the view, processes it using the model,
and returns formatted results or error messages.
"""

from models.fraction import Fraction, parse_fraction_list, sort_fractions


class FractionController:
    """
    Controller for fraction operations.

    This class handles calculations, comparisons, and sorting operations.
    It does not contain graphical interface code.
    """

    def calculate(self, first_text: str, second_text: str, operator: str):
        """
        Perform an arithmetic operation between two fractions.

        Args:
            first_text (str): First fraction entered by the user.
            second_text (str): Second fraction entered by the user.
            operator (str): Arithmetic operator: "+", "-", "*", or "/".

        Returns:
            dict: Operation result or error message.
        """
        try:
            first_fraction = Fraction.from_string(first_text)
            second_fraction = Fraction.from_string(second_text)

            result = self._apply_operation(
                first_fraction,
                second_fraction,
                operator,
            )

            return {
                "success": True,
                "operation": (
                    f"{first_fraction} {operator} "
                    f"{second_fraction} = {result}"
                ),
                "result": str(result),
                "mixed_number": result.to_mixed_number(),
                "decimal": result.to_decimal(),
            }

        except ValueError as error:
            return {
                "success": False,
                "error": str(error),
            }

    def _apply_operation(
        self,
        first_fraction: Fraction,
        second_fraction: Fraction,
        operator: str,
    ):
        """
        Apply the selected arithmetic operation.

        Args:
            first_fraction (Fraction): First fraction object.
            second_fraction (Fraction): Second fraction object.
            operator (str): Arithmetic operator.

        Returns:
            Fraction: Result of the operation.

        Raises:
            ValueError: If the operator is invalid.
        """
        if operator == "+":
            return first_fraction.add(second_fraction)

        if operator == "-":
            return first_fraction.subtract(second_fraction)

        if operator == "*":
            return first_fraction.multiply(second_fraction)

        if operator == "/":
            return first_fraction.divide(second_fraction)

        raise ValueError("Invalid operator.")

    def compare(self, first_text: str, second_text: str):
        """
        Compare two fractions.

        Args:
            first_text (str): First fraction entered by the user.
            second_text (str): Second fraction entered by the user.

        Returns:
            dict: Comparison result or error message.
        """
        try:
            first_fraction = Fraction.from_string(first_text)
            second_fraction = Fraction.from_string(second_text)

            if first_fraction == second_fraction:
                message = f"{first_fraction} is equal to {second_fraction}"
            elif first_fraction > second_fraction:
                message = f"{first_fraction} is greater than {second_fraction}"
            else:
                message = f"{first_fraction} is less than {second_fraction}"

            return {
                "success": True,
                "result": message,
            }

        except ValueError as error:
            return {
                "success": False,
                "error": str(error),
            }

    def order_fractions(self, text: str, descending: bool = False):
        """
        Sort multiple fractions.

        Args:
            text (str): Fractions separated by commas.
            descending (bool): If True, sorts from greatest to smallest.

        Returns:
            dict: Ordered fractions or error message.
        """
        try:
            fractions = parse_fraction_list(text)
            ordered_fractions = sort_fractions(
                fractions,
                reverse=descending,
            )

            ordered_text = ", ".join(str(fraction) for fraction in ordered_fractions)

            return {
                "success": True,
                "result": ordered_text,
            }

        except ValueError as error:
            return {
                "success": False,
                "error": str(error),
            }
