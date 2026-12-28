import unittest

from examples.price import discounted_cents


class PriceTests(unittest.TestCase):
    def test_quarter_off(self):
        self.assertEqual(discounted_cents(999, 25), 749)
