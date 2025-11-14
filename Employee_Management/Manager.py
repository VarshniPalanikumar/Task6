from Employee_Management.Employee import Employee


class Manager(Employee):
    def __init__(self,name,salary):
        super().__init__(name,salary)
        self.hra=0.4*self.get_salary()
        self.da= 0.3*self.get_salary()
        self.bonus=5000
        self.deduction=0.05*self.get_salary()
    def cal_salary(self):
        sal= self.get_salary()+self.da+self.hra-self.deduction
        return sal