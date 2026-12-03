import unittest
from orders import cancel


class CancellationTests(unittest.TestCase):
    def test_paid_order_is_refunded_once(self):
        order = {"status": "paid", "amount": 125}
        refunds = []
        cancel(order, refunds)
        self.assertEqual(order["status"], "cancelled")
        self.assertEqual(refunds, [125])
        cancel(order, refunds)
        self.assertEqual(refunds, [125])

    def test_unpaid_order_has_no_refund(self):
        refunds = []
        cancel({"status": "unpaid", "amount": 125}, refunds)
        self.assertEqual(refunds, [])
