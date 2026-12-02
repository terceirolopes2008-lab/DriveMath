import unittest

from backend.calculations.functions import evaluate_function
from backend.calculations.limits import calculate_limit
from backend.calculations.derivatives import calculate_derivatives
from backend.calculations.integrals import calculate_integral
from backend.calculations.simulation import simulate


class MathModuleTests(unittest.TestCase):
    def test_function_quadratic_table(self):
        result = evaluate_function({"kind": "quadratic", "a": 1, "b": 0, "c": 0, "xmin": -2, "xmax": 2})
        self.assertEqual(result["type"], "Quadrática")
        self.assertEqual(len(result["table"]), 11)

    def test_two_sided_limit_does_not_exist(self):
        result = calculate_limit({"expression": "1/x", "point": "0", "direction": "both"})
        self.assertFalse(result["exists"])

    def test_derivative(self):
        result = calculate_derivatives({"expression": "x^3", "second": True})
        self.assertEqual(result["first"], "3*x**2")
        self.assertEqual(result["second"], "6*x")

    def test_definite_integral(self):
        result = calculate_integral({"expression": "x", "definite": True, "lower": 0, "upper": 2})
        self.assertEqual(result["result"], "2")

    def test_distance_differs_when_reversing(self):
        result = simulate({"s0": 0, "v0": 2, "a": -2, "duration": 3})
        self.assertEqual(result["displacement"], -3)
        self.assertEqual(result["distance"], 5)
        self.assertEqual(result["turnTime"], 1)


if __name__ == "__main__":
    unittest.main()
