from BankAccont.Base_BankAccount import BankAccount


class CurrentAccount(BankAccount):
    def __init__(self,account_number,balance):
        super().__init__(account_number,balance)
        self.min_balance = 2000

    def withdraw(self,amount):
        if self.getbalance() - amount >= self.min_balance:
            bal= self.getbalance() - amount
            print("Balance after withdraw is: ",bal)
        else:
            print("Insufficient balance! Minium Balance of",self.min_balance,"should be maintained.")