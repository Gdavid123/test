from unittest import TestCase
from orders import cancel


class TriggerAcceptance(TestCase):
    def test_cancel_preserves_prior_refunds(self):
        refunds = [5]
        order = {"status": "paid", "amount": 11}
        cancel(order, refunds)
        self.assertEqual(refunds, [5, 11])
        self.assertEqual(order["status"], "cancelled")
