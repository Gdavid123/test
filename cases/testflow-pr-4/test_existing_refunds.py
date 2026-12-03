import unittest

from orders import cancel


class RefundHistoryTests(unittest.TestCase):
    def test_invalid_amount_preserves_previous_refunds(self):
        refunds = [15]
        with self.assertRaises(ValueError):
            cancel({"status": "paid", "amount": -1}, refunds)
        self.assertEqual(refunds, [15])
