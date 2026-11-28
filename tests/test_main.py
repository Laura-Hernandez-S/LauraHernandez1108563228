from contextlib import redirect_stdout
from io import StringIO
import unittest
from unittest.mock import patch

from main import calculate_operations, main


class CalculateOperationsTests(unittest.TestCase):
    def test_calculates_all_operations(self) -> None:
        self.assertEqual(calculate_operations(8, 2), (10, 6, 16, 4))

    def test_returns_no_division_result_for_zero_divisor(self) -> None:
        self.assertEqual(calculate_operations(8, 0), (8, 8, 0, None))


class MainTests(unittest.TestCase):
    def test_prints_results_for_two_numbers(self) -> None:
        output = StringIO()
        with patch("builtins.input", side_effect=["9", "3"]), redirect_stdout(output):
            main()

        self.assertEqual(
            output.getvalue().splitlines(),
            [
                "Suma: 12",
                "Resta: 6",
                "Multiplicación: 27",
                "División: 3",
                "Gracias por usar la calculadora",
            ],
        )

    def test_reports_division_by_zero(self) -> None:
        output = StringIO()
        with patch("builtins.input", side_effect=["9", "0"]), redirect_stdout(output):
            main()

        self.assertEqual(
            output.getvalue().splitlines(),
            [
                "Suma: 9",
                "Resta: 9",
                "Multiplicación: 0",
                "División: no es posible dividir entre cero",
                "Gracias por usar la calculadora",
            ],
        )


if __name__ == "__main__":
    unittest.main()
