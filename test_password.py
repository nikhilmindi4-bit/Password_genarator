import unittest

from Password_generator import ALPHABET, generate_password


class PasswordTests(unittest.TestCase):
    def test_default(self):
        self.assertEqual(len(generate_password()), 12)

    def test_lengths_and_characters(self):
        for size in (1, 16, 32):
            password = generate_password(size)
            self.assertEqual(len(password), size)
            self.assertTrue(set(password) <= set(ALPHABET))

    def test_invalid_lengths(self):
        for size in (0, -1, True, "12", 1.5, None):
            with self.subTest(size=size), self.assertRaises(ValueError):
                generate_password(size)
