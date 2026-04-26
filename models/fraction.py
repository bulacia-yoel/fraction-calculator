"""
Fraction model.

This module contains the Fraction class and helper functions used to
perform arithmetic operations, comparisons, simplification, parsing,
and sorting of rational numbers.
"""


class Fraction:
    """
    Represents a mathematical fraction.

    A fraction is composed of a numerator and a denominator.
    The fraction is automatically simplified when it is created.
    """

    def __init__(self, numerator: int, denominator: int = 1):
        """
        Initialize a Fraction object.

        Args:
            numerator (int): The numerator of the fraction.
            denominator (int): The denominator of the fraction.

        Raises:
            ValueError: If the denominator is zero.
        """
        if denominator == 0:
            raise ValueError("The denominator cannot be zero.")

        self.numerator = numerator
        self.denominator = denominator
        self.simplify()

    def simplify(self):
        """
        Simplify the fraction using the greatest common divisor.

        Also ensures that the denominator is always positive.
        """
        divisor = self.gcd(abs(self.numerator), abs(self.denominator))

        self.numerator = self.numerator // divisor
        self.denominator = self.denominator // divisor

        # Keep the negative sign in the numerator.
        if self.denominator < 0:
            self.numerator = self.numerator * -1
            self.denominator = self.denominator * -1

    @staticmethod
    def gcd(first_number: int, second_number: int) -> int:
        """
        Calculate the greatest common divisor using Euclid's algorithm.

        Args:
            first_number (int): First integer number.
            second_number (int): Second integer number.

        Returns:
            int: The greatest common divisor.
        """
        while second_number != 0:
            first_number, second_number = (
                second_number,
                first_number % second_number,
            )

        if first_number == 0:
            return 1

        return first_number

    @staticmethod
    def from_string(text: str):
        """
        Create a Fraction object from a string.

        Accepted formats:
            "3/4"
            "-5/2"
            "8"

        Args:
            text (str): Text entered by the user.

        Returns:
            Fraction: A Fraction object.

        Raises:
            ValueError: If the text has an invalid format.
        """
        text = text.strip()

        if text == "":
            raise ValueError("Empty fraction.")

        if "/" in text:
            return Fraction._from_fraction_format(text)

        return Fraction._from_integer_format(text)

    @staticmethod
    def _from_fraction_format(text: str):
        """
        Convert a text in numerator/denominator format into a Fraction.

        Args:
            text (str): Fraction text.

        Returns:
            Fraction: A Fraction object.

        Raises:
            ValueError: If the format is invalid.
        """
        parts = text.split("/")

        if len(parts) != 2:
            raise ValueError("Invalid fraction format.")

        numerator_text = parts[0].strip()
        denominator_text = parts[1].strip()

        if numerator_text == "" or denominator_text == "":
            raise ValueError("Invalid fraction format.")

        try:
            numerator = int(numerator_text)
            denominator = int(denominator_text)
        except ValueError as error:
            raise ValueError(
                "The numerator and denominator must be integers."
            ) from error

        return Fraction(numerator, denominator)

    @staticmethod
    def _from_integer_format(text: str):
        """
        Convert an integer text into a Fraction.

        Example:
            "5" becomes 5/1.

        Args:
            text (str): Integer text.

        Returns:
            Fraction: A Fraction object.

        Raises:
            ValueError: If the text is not an integer.
        """
        try:
            numerator = int(text)
        except ValueError as error:
            raise ValueError("Invalid fraction format.") from error

        return Fraction(numerator, 1)

    def add(self, other):
        """
        Add this fraction with another fraction.

        Args:
            other (Fraction): The other fraction.

        Returns:
            Fraction: The result of the addition.
        """
        numerator = (
            self.numerator * other.denominator
            + other.numerator * self.denominator
        )
        denominator = self.denominator * other.denominator

        return Fraction(numerator, denominator)

    def subtract(self, other):
        """
        Subtract another fraction from this fraction.

        Args:
            other (Fraction): The other fraction.

        Returns:
            Fraction: The result of the subtraction.
        """
        numerator = (
            self.numerator * other.denominator
            - other.numerator * self.denominator
        )
        denominator = self.denominator * other.denominator

        return Fraction(numerator, denominator)

    def multiply(self, other):
        """
        Multiply this fraction by another fraction.

        Args:
            other (Fraction): The other fraction.

        Returns:
            Fraction: The result of the multiplication.
        """
        numerator = self.numerator * other.numerator
        denominator = self.denominator * other.denominator

        return Fraction(numerator, denominator)

    def divide(self, other):
        """
        Divide this fraction by another fraction.

        Args:
            other (Fraction): The other fraction.

        Returns:
            Fraction: The result of the division.

        Raises:
            ValueError: If the other fraction is zero.
        """
        if other.numerator == 0:
            raise ValueError("Cannot divide by zero.")

        numerator = self.numerator * other.denominator
        denominator = self.denominator * other.numerator

        return Fraction(numerator, denominator)

    def to_decimal(self):
        """
        Convert the fraction to decimal format.

        Returns:
            float: Decimal value of the fraction.
        """
        return self.numerator / self.denominator

    def to_mixed_number(self):
        """
        Convert an improper fraction to mixed number format.

        Example:
            5/4 becomes 1 1/4.

        Returns:
            str: Mixed number representation.
        """
        if abs(self.numerator) < self.denominator:
            return str(self)

        whole_part = self.numerator // self.denominator
        remainder = abs(self.numerator % self.denominator)

        if remainder == 0:
            return str(whole_part)

        return f"{whole_part} {remainder}/{self.denominator}"

    def __str__(self):
        """
        Return the fraction as text.

        Returns:
            str: Fraction in readable format.
        """
        if self.denominator == 1:
            return str(self.numerator)

        return f"{self.numerator}/{self.denominator}"

    def __eq__(self, other):
        """
        Check if two fractions are equal.

        Args:
            other (Fraction): The other fraction.

        Returns:
            bool: True if both fractions are equal.
        """
        return (
            self.numerator == other.numerator
            and self.denominator == other.denominator
        )

    def __lt__(self, other):
        """
        Check if this fraction is less than another fraction.

        Args:
            other (Fraction): The other fraction.

        Returns:
            bool: True if this fraction is less than the other.
        """
        return (
            self.numerator * other.denominator
            < other.numerator * self.denominator
        )

    def __le__(self, other):
        """
        Check if this fraction is less than or equal to another fraction.

        Args:
            other (Fraction): The other fraction.

        Returns:
            bool: True if this fraction is less than or equal to the other.
        """
        return self == other or self < other

    def __gt__(self, other):
        """
        Check if this fraction is greater than another fraction.

        Args:
            other (Fraction): The other fraction.

        Returns:
            bool: True if this fraction is greater than the other.
        """
        return not self.__le__(other)

    def __ge__(self, other):
        """
        Check if this fraction is greater than or equal to another fraction.

        Args:
            other (Fraction): The other fraction.

        Returns:
            bool: True if this fraction is greater than or equal to the other.
        """
        return not self.__lt__(other)


def parse_fraction_list(text: str):
    """
    Convert a comma-separated text into a list of fractions.

    Example:
        "1/2, 3/4, 2/3"

    Args:
        text (str): Text containing several fractions.

    Returns:
        list: List of Fraction objects.

    Raises:
        ValueError: If the input is empty or contains invalid fractions.
    """
    if text.strip() == "":
        raise ValueError("You must enter at least one fraction.")

    parts = text.split(",")
    fractions = []

    for part in parts:
        fraction = Fraction.from_string(part)
        fractions.append(fraction)

    return fractions


def sort_fractions(fractions, reverse: bool = False):
    """
    Sort a list of fractions.

    Args:
        fractions (list): List of Fraction objects.
        reverse (bool): If True, sorts from greatest to smallest.

    Returns:
        list: Sorted list of fractions.
    """
    return sorted(fractions, reverse=reverse)
