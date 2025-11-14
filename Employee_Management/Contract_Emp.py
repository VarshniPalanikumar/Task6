from Employee_Management.Employee import Employee


class Contract_Employee(Employee):
    def __init__(self,name,salary,days):
        super().__init__(name,salary)
        self.pay=500
        self.days=days
    def cal_salary(self):
        Net_pay=self.get_salary()+(self.pay*self.days)
        return Net_pay
