import unittest
from src.app import add

class TestApp(unittest.TestCase):
    def test_add_fails_on_purpose(self):
        # Deliberate fault-injection for Item 4
        self.assertEqual(add(2, 2), 5)

if __name__ == "__main__":
    unittest.main()