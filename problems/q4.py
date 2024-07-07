
# > You want to go above and beyond to impress your users. Using your knowledge of bank accounts, create and implement another useful method for the BankAccount class. Be sure to give it a docstring and comments so your team knows about the additional functionality!

from datetime import datetime

class BankAccount:

	def __init__(self, name, initial_balance): 	# Initialize the BankAccount object with name, balance, and first transaction
		self.__name = name
		self.__balance = initial_balance
		self.__transactions = list([dict(
			type = 'initial deposit',
			amount = self.__balance,
			date_time = datetime.now()
		)])

	def deposit(self, amount): 	# Add deposit amount to the balance and record transaction
		self.__balance += amount
		self.__transactions.append(dict(
			type = 'deposit',
			amount = amount,
			date_time = datetime.now()
		))

	def withdraw(self, amount):  # Subtract withdraw amount from the balance and record transaction
		if amount > self.__balance:
			print("Insufficient funds")
		else:
			self.__balance -= amount
			self.__transactions.append(dict(
				type = 'withdraw',
				amount = amount,
				date_time = datetime.now()
			))

	def transaction_history(self):  # prints the tranaction records
		for transaction in self.__transactions:
			print(
				f"transaction=> type: {transaction['type']} amount: {transaction['amount']} date/time: {transaction['date_time']}"
			)
	
	def get_balance(self):
		return self.__balance

account = BankAccount("John Doe", 1000)
account.deposit(500)
account.withdraw(200)
account.withdraw(1500)  # Insufficient funds.
print(account.get_balance())
account.transaction_history()
