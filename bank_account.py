class BankAccount:
    def __init__(self,name, balance):
        self.account_holder = name
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount} to your accunt. New balance: {self.balance}")
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds. Withdrawal failed.")
        else:
            self.balance -= amount
            print(f"Withdrew {amount} from your account. New balance: {self.balance}")  
    def __str__(self):
        return f"Account holder: {self.account_holder} \n  Balance: {self.balance}"
obj = BankAccount("John Doe", 1000)
print(obj)
obj.deposit(500)
print(obj)
obj.withdraw(200)
print(obj)
obj.withdraw(1500)
print(obj)
obj.withdraw(1300)
print(obj)