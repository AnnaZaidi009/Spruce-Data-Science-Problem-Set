import unittest
import sys as system
system.path.append('../problems')
from q3 import unique_elements

class TestUniqueElements(unittest.TestCase):

    def test_list_with_order(self):
        lst = [4, 2, 3, 2, 1, 4, 5, 4]
        expected_result = [4, 2, 3, 1, 5]
        self.assertEqual(unique_elements(lst), expected_result)

    def test_empty_list(self):
        self.assertEqual(unique_elements([]), [])

    def test_list_with_duplicates(self):
        lst = [1, 2, 3, 2, 4, 1, 5, 6, 6, 7, 3]
        expected_result = [1, 2, 3, 4, 5, 6, 7]
        self.assertEqual(unique_elements(lst), expected_result)

    def test_list_with_no_duplicates(self):
        lst = [1, 2, 3, 4, 5]
        expected_result = [1, 2, 3, 4, 5]
        self.assertEqual(unique_elements(lst), expected_result)

if __name__ == '__main__':
    unittest.main()
