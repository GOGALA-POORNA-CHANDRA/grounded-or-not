import unittest
from checker import check_answer


class TestChecker(unittest.TestCase):

    def setUp(self):
        self.policy = "Customers can return items. Shipping is free."

    def test_supported(self):
        result = check_answer(self.policy, "Shipping is free.")

        self.assertEqual(result[0]["verdict"], "supported")

    def test_unsupported(self):
        result = check_answer(self.policy, "Gift cards are refundable.")

        self.assertEqual(result[0]["verdict"], "not_found")

    def test_mixed(self):
        answer = "Shipping is free. Gift cards are refundable."
        result = check_answer(self.policy, answer)

        self.assertEqual(result[0]["verdict"], "supported")
        self.assertEqual(result[1]["verdict"], "not_found")


if __name__ == "__main__":
    unittest.main()
