import unittest

import calc


class TestCalcEvaluator(unittest.TestCase):
    def test_basic_arithmetic(self):
        self.assertEqual(calc.evaluate_expression("2 + 3 * 4"), 14.0)

    def test_parentheses(self):
        self.assertEqual(calc.evaluate_expression("(2 + 3) * 4"), 20.0)

    def test_unary_minus(self):
        self.assertEqual(calc.evaluate_expression("-5"), -5.0)
        self.assertEqual(calc.evaluate_expression("-5 ** 2"), -25.0)

    def test_power(self):
        self.assertEqual(calc.evaluate_expression("2 ** 3"), 8.0)

    def test_division(self):
        self.assertEqual(calc.evaluate_expression("8 / 2"), 4.0)

    def test_division_by_zero(self):
        with self.assertRaises(calc.CalculatorError):
            calc.evaluate_expression("1 / 0")

    def test_empty_expression(self):
        with self.assertRaises(calc.CalculatorError):
            calc.evaluate_expression("   ")

    def test_invalid_syntax(self):
        with self.assertRaises(calc.CalculatorError):
            calc.evaluate_expression("1 +")

    def test_unsafe_nodes(self):
        with self.assertRaises(calc.CalculatorError):
            calc.evaluate_expression("__import__('os').system('echo nope')")


if __name__ == "__main__":
    unittest.main()
