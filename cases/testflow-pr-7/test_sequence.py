import unittest
from orders import cancel


class SequenceTests(unittest.TestCase):
    def test_negative_refund_is_rejected(self):
        order = {"status": "paid", "amount": -9}
        refunds = []
        with self.assertRaises(ValueError):
            cancel(order, refunds)
        self.assertEqual(order["status"], "paid")
        self.assertEqual(refunds, [])

    def test_rejection_preserves_previous_refunds(self):
        refunds = [12]
        with self.assertRaises(ValueError):
            cancel({"status": "paid", "amount": -1}, refunds)
        self.assertEqual(refunds, [12])
