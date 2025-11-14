from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary
    def get_salary(self):
        return self.__salary
    @abstractmethod
    def cal_salary(self):
        pass
    def __str__(self):
        return f'Name: {self.name},Basic_pay: {self.get_salary()}'