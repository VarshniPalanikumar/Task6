from BankAccont.CurrentAcc import CurrentAccount
from BankAccont.SavingsAccount import SavingsAccount

print("----Current Account----")
c1= CurrentAccount("123456789",10000)
print(f"Account_Number: {c1.accountNumber}, Total Balance: {c1.getbalance()}")
dep1=int(input("Enter Deposit Amount in your current account: "))
print("Total Balance of Current account after deposit: ",c1.deposit(dep1))
with1 = int(input("Withdraw Amount:"))
c1.withdraw(with1)

print("\n-----Savings Account-----")
s1=SavingsAccount(987643,10000)
print(f"Account_Number: {s1.accountNumber}, Total Balance: {s1.getbalance()}")
dep=int(input("Enter the amount you want to deposit:"))
totAmt=s1.deposit(dep)
print(f"Total amount after deposit is: {totAmt}")
rem=int(input("Enter the amount you want to withdraw:"))
totAmt=s1.withdraw(rem)
print(f"Total amount after withdraw is: {totAmt}")
Interest=s1.save_acc()
print(f"Total balance with interest rate :{Interest}")