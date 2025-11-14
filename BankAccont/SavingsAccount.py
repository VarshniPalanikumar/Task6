from BankAccont.Base_BankAccount import BankAccount


class SavingsAccount(BankAccount):
    def __init__(self,accountNumber, balance):
        super().__init__(accountNumber, balance)
        self.interest_rate = 5
    def save_acc(self):
        total = ((self.getbalance()*self.interest_rate)/100)+self.getbalance()
        return total
