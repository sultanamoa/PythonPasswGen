import os
import string
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import randPassword as rp  # noqa: E402


class TestGenerate(unittest.TestCase):
    def test_length_and_classes(self):
        for n in (4, 8, 16, 64):
            pw = rp.generate(n)
            self.assertEqual(len(pw), n)
            self.assertTrue(any(c in string.ascii_lowercase for c in pw))
            self.assertTrue(any(c in string.ascii_uppercase for c in pw))
            self.assertTrue(any(c in string.digits for c in pw))
            self.assertTrue(any(c in rp.SYMBOLS for c in pw))

    def test_only_allowed_characters(self):
        allowed = set(string.ascii_letters + string.digits + rp.SYMBOLS)
        for _ in range(200):
            self.assertTrue(set(rp.generate(32)) <= allowed)

    def test_excluded_classes(self):
        pw = rp.generate(40, symbols=False, upper=False)
        self.assertTrue(set(pw) <= set(string.ascii_lowercase + string.digits))

    def test_no_ambiguous(self):
        for _ in range(100):
            self.assertFalse(set(rp.generate(40, no_ambiguous=True)) & rp.AMBIGUOUS)

    def test_errors(self):
        with self.assertRaises(ValueError):
            rp.generate(3)  # 4 classes need length >= 4
        with self.assertRaises(ValueError):
            rp.generate(8, lower=False, upper=False, digits=False, symbols=False)

    def test_entropy(self):
        self.assertAlmostEqual(rp.entropy_bits(10, upper=False, symbols=False), 10 * 5.169925, places=3)

    def test_cli(self):
        self.assertEqual(rp.main(["-l", "12", "-n", "2"]), 0)


if __name__ == "__main__":
    unittest.main()
