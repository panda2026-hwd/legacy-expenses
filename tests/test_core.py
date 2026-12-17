import io
import unittest
from decimal import Decimal

from legacy_expenses.core import calculate_total


class CalculateTotalTests(unittest.TestCase):
    def test_expenses_are_added(self):
        source = io.StringIO("description,amount,type\nTaxi,12.50,expense\nMeal,7.50,expense\n")
        self.assertEqual(calculate_total(source), Decimal("20.00"))

    def test_refund_reduces_total(self):
        source = io.StringIO("description,amount,type\nHotel,100.00,expense\nRefund,20.00,refund\n")
        self.assertEqual(calculate_total(source), Decimal("80.00"))

    def test_refund_without_expenses_produces_negative_total(self):
        source = io.StringIO("description,amount,type\nRefund,20.00,refund\n")
        self.assertEqual(calculate_total(source), Decimal("-20.00"))

    def test_unknown_type_is_rejected(self):
        source = io.StringIO("description,amount,type\nOther,1.00,charge\n")
        with self.assertRaises(ValueError):
            calculate_total(source)


if __name__ == "__main__":
    unittest.main()

