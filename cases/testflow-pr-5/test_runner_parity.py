import unittest
from orders import cancel


class RunnerParityTests(unittest.TestCase):
    def test_second_order_remains_refundable_after_duplicate_first_cancel(self):
        refunds = []
        first = {"status": "paid", "amount": 12}
        second = {"status": "paid", "amount": 31}
        for order in (first, first, second):
            cancel(order, refunds)
        self.assertEqual(refunds, [12, 31])
        self.assertEqual(second["status"], "cancelled")
