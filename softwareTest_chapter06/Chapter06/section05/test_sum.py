import unittest
def my_sum(a, b):
    return a + b
class MyTest(unittest.TestCase):
    def test_sum(self):
        result = my_sum(2, 3)
        self.assertEqual(result, 5)
