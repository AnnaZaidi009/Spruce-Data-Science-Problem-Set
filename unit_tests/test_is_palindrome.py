import unittest
import sys as system
system.path.append('../problems')
from q2 import is_palindrome

class TestIsPalindrome(unittest.TestCase):

    def test_valid_palindrome(self):
        self.assertTrue(is_palindrome("madam"))

    def test_valid_palindrome_with_case(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal, Panama!"))

    def test_invalid_palindrome(self):
        self.assertFalse(is_palindrome("Madam Arora teaches malayalam"))

if __name__ == '__main__':
    unittest.main()
