"""Checks against hand-computed cases."""
import unittest

from paired_noise import generate, EXAMPLE


class PairedNoiseTests(unittest.TestCase):
    def test_example(self):
        value = generate(**EXAMPLE)
        self.assertEqual(len(value), 4)
        self.assertEqual(value, generate(4, -0.8, 17))
        self.assertNotEqual(value, generate(4, -0.8, 18))

    def test_perfect_anticorrelation(self):
        for x, y in generate(50, -1, 42):
            self.assertEqual(x, -y)

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            generate(**{'rows': 2, 'rho': -1.001, 'seed': 42})
