import unittest
from orders import cancel


class ValidationTests(unittest.TestCase):
    def test_negative_amount_is_rejected_without_side_effects(self):
        order = {"status": "paid", "amount": -10}
        refunds = []
        with self.assertRaises(ValueError):
            cancel(order, refunds)
        self.assertEqual(order["status"], "paid")
        self.assertEqual(refunds, [])

    def test_zero_amount_order_can_be_cancelled(self):
        order = {"status": "paid", "amount": 0}
        refunds = []
        cancel(order, refunds)
        self.assertEqual(order["status"], "cancelled")
        self.assertEqual(refunds, [0])
