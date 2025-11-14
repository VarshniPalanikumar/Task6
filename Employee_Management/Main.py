from Employee_Management.Contract_Emp import Contract_Employee
from Employee_Management.Manager import Manager
from Employee_Management.RegularEmployee import RegularEmp

print("----Manager----")
man=Manager("Priyanka",50000)
print(man)
Net_pay=man.cal_salary()
print(f'Net Salary for Manager {man.name} is: {Net_pay}')

print("\n-----Regular Employee-----")
RegEmp1 = RegularEmp("Raju",20000)
print(RegEmp1)
Net_Sal=RegEmp1.cal_salary()
print(f'Net Salary for Regular Employee {RegEmp1.name}:',Net_Sal)

print("\n----Contract Employee----")
con=Contract_Employee("Hari",10000,10)
print(con)
Net_Pay=con.cal_salary()
print(f'Net Salary for Regular Employee {con.name}:',Net_Pay)