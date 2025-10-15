class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, money):
        self.balance += money
        print(f"\nBalance Added Successfully ")

    def withdraw(self, money):
        if self.balance >= money:
            self.balance -= money
            print(f"\nBalance Withdrowed Successfully ")
        else:
            print("Opps,Money Is Not Enough")

    def __str__(self):
        return f"Owner: {self.owner}\nBalance: ${self.balance}"


account1 = Account("Ahmad", 250)
account1.deposit(50)  # // Add Balance To Account
print(account1)

account1.withdraw(120)  # // Withdrwo Balance From Account
print(account1)
