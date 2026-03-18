from random import randint
from datetime import datetime

class Account:
    def _init_(self, account_number, account_type, account_name, id_card_number):
        self.account_ID = randint(1000, 9999)
        self.account_number = account_number
        self.account_type = account_type
        self.account_name = account_name
        self.id_card_number = id_card_number
        self.account_balance = 0.0
        self.transactions = []

    def _str_(self):
        return f"""
        Account ID: {self.account_ID}
        Account Number: {self.account_number}
        Account Type: {self.account_type}
        Account Name: {self.account_name}
        ID Card Number: {self.id_card_number}
        Account Balance: {self.account_balance}
        """

    # ✅ Deposit
    def deposit(self, amount, source="Cash"):
        self.account_balance += amount
        self.record_transaction(amount, "deposit", source)
        print(f"Deposit successful: {amount} credited to {self.account_name}")

    # ✅ Withdrawal
    def withdrawal(self, amount, agent="Agent"):
        if self.account_balance >= amount:
            self.account_balance -= amount
            self.record_transaction(amount, "withdrawal", agent)
            print(f"Withdrawal successful: {amount} debited from {self.account_name}")
        else:
            print("Insufficient Balance")

    # ✅ Transfer
    def transfer(self, amount, recipient_account):
        if self.account_balance >= amount:
            self.account_balance -= amount
            recipient_account.account_balance += amount
            self.record_transaction(amount, "transfer", recipient_account.account_number)
            recipient_account.record_transaction(amount, "deposit", self.account_number)
            print(f"Transfer successful: {amount} sent to {recipient_account.account_name}")
        else:
            print("Insufficient Balance for transfer")

    #  Check Balance
    def check_balance(self):
        print(f"Account Balance for {self.account_name}: {self.account_balance}")
        return self.account_balance

    #  Check Last Transactions
    def check_last_transactions(self, n=5):
        print(f"Last {n} transactions for {self.account_name}:")
        for trans in self.transactions[-n:]:
            print(trans)

    # Internal helper
    def record_transaction(self, amount, trans_type, account_involved):
        trans_id = randint(1, 1000000)
        date = datetime.today().strftime("%Y-%m-%d %H:%M:%S")
        trans = {
            "transaction_ID": trans_id,
            "type": trans_type,
            "amount": amount,
            "date": date,
            "account_Involved": account_involved
        }
        self.transactions.append(trans)


#  Example Simulation
acc1 = Account("112323", "Normal", "John Doe", "23448294")
acc2 = Account("445566", "Normal", "Jane Smith", "99887766")

print(acc1)
print(acc2)

# Deposit
acc1.deposit(2000, "Cash")
# Withdrawal
acc1.withdrawal(500, "Agent 123")
# Transfer
acc1.transfer(1000, acc2)

# Check balances
acc1.check_balance()
acc2.check_balance()

# Check last transactions
acc1.check_last_transactions()
acc2.check_last_transactions()