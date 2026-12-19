import unittest
from app import summarize_sales


class TestSales(unittest.TestCase):

    def test_total_sales(self):
        orders = [
            {"amount": 100},
            {"amount": 250},
            {"amount": 150}
        ]
        result = summarize_sales(orders)

        self.assertEqual(result["orders"], 3)
        self.assertEqual(result["revenue"], 0.0)


if __name__ == "__main__":
    unittest.main()
    
