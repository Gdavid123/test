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
