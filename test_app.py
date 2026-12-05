import unittest
from app import add , multiply

class TestCalculator(unittest.TestCase):
  def test_add(self):
    self.assertEqual(add(2,3),5)
  def test_multiply(self):
    self.assertEqual(multiply(5,3),15)

if __name__ == '__main__':
  unittest.main()
