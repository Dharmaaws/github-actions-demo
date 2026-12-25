
import unittest
from app import add_numbers, greet

class TestApplication(unittest.TestCase):

    def test_add_numbers(self):
        self.assertEqual(add_numbers(10, 20), 30)

    def test_greet(self):
        self.assertEqual(greet("Dharma"), "Hello, Dharma!")

if __name__ == "__main__":
    unittest.main()
