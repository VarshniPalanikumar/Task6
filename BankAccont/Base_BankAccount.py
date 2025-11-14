class BankAccount:
    def __init__(self, accountNumber, balance):
        self.accountNumber = accountNumber
        self.__balance = balance

    def getbalance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        if amount < self.__balance:
            self.__balance -= amount
        else:
            print("withdraw amount exceeds balance")
        return self.__balance