class Employee:
    def __init__(self, basic):
        self.basic = basic
    def gross_salary(self):
        return self.basic
    def net_salary(self):
        tax = self.basic * 0.10
        return self.basic - tax
e1 = Employee(30000)
print("Gross Salary =", e1.gross_salary())
print("Net Salary =", e1.net_salary())