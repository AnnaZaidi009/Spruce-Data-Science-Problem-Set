import unittest
from io import StringIO
import sys as system
system.path.append('../problems')
from q4 import BankAccount

class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount("John Doe", 1000)

    def test_initial_balance(self):
        self.assertEqual(self.account.get_balance(), 1000)

    def test_deposit(self):
        self.account.deposit(500)
        self.assertEqual(self.account.get_balance(), 1500)

    def test_withdrawl(self):
        self.account.withdraw(200)
        self.assertEqual(self.account.get_balance(), 800)

    def test_invalid_withdraw(self):
        output_string = StringIO()
        system.stdout = output_string

        self.account.withdraw(2000)
        self.assertEqual(output_string.getvalue().strip(), "Insufficient funds")

if __name__ == '__main__':
    unittest.main()
