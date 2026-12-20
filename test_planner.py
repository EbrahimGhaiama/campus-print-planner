import unittest
from planner import plan


class PrintShopTests(unittest.TestCase):
    def test_regular_shift(self):
        self.assertEqual(plan(120, 90), (15, 10, 165000))

    def test_no_binding_time(self):
        self.assertEqual(plan(120, 0), (0, 0, 0))

    def test_against_every_small_job_mix(self):
        for printer in range(31):
            for binder in range(31):
                expected = max(
                    5000 * x + 9000 * y
                    for x in range(printer // 4 + 1)
                    for y in range(printer // 6 + 1)
                    if 4 * x + 6 * y <= printer and 2 * x + 6 * y <= binder
                )
                x, y, value = plan(printer, binder)
                self.assertLessEqual(4 * x + 6 * y, printer)
                self.assertLessEqual(2 * x + 6 * y, binder)
                self.assertEqual(value, expected)
                self.assertEqual(value, 5000 * x + 9000 * y)
