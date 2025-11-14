from Employee_Management.Employee import Employee


class RegularEmp(Employee):
    def __init__(self,name,salary):
        super().__init__(name,salary)
        self.da=0.2*self.get_salary()
        self.hra=0.4*self.get_salary()
        self.deduction=0.03*self.get_salary()

    def cal_salary(self):
        sal= self.get_salary()+self.da+self.hra-self.deduction
        return sal
