class BankAccount:
    def _init_(self):
        self.balance = 0
    def deposit(self,amount):
        self.balance = self.balance + amount
    def withdraw(self,amount):
        self.balance = self.balance - amount
    def display(self):
        print("Balance =",self.balance)
b1 = BankAccount()
b1.deposit(1000)
b1.withdraw(200)
b1.display()

