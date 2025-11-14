from Vehicle_Rental.Vehicle import Vehicle


class Bike(Vehicle):
    def __init__(self,model,rental_rate,hrs):
        super().__init__(model,rental_rate)
        self.hrs = hrs

    def __str__(self):
        return f'Vehicle Model: {self.model}, Total Hours used: {self.hrs}'
    def calc_rent(self):
        return self.get_rate() * self.hrs