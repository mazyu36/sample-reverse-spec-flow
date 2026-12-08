import unittest
from counter import Counter


class CounterTest(unittest.TestCase):
    def test_initial(self):
        self.assertEqual(Counter().value(), 0)

    def test_accumulates(self):
        counter = Counter()
        self.assertEqual(counter.add(2), 2)
        self.assertEqual(counter.add(3), 5)

    def test_rejects_invalid_and_keeps_state(self):
        counter = Counter()
        counter.add(2)
        for invalid in [-1, True, 1.5, "1"]:
            with self.assertRaises(ValueError):
                counter.add(invalid)
            self.assertEqual(counter.value(), 2)


if __name__ == "__main__":
    unittest.main()
