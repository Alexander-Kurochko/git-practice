import unittest
from app import get_user_name


class TestUserIntegration(unittest.TestCase):

    def test_get_user_name(self):
        self.assertEqual(get_user_name(1), "Alex")


if __name__ == "__main__":
    unittest.main()
