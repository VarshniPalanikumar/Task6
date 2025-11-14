from abc import ABC, abstractmethod


class Vehicle(ABC):
    def __init__(self,model,rental_rate):
        self.model=model
        self.__rental_rate=rental_rate
    def get_rate(self):
        return self.__rental_rate
    @abstractmethod
    def calc_rent(self):
        pass