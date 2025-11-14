from Vehicle_Rental.Vehicle import Vehicle


class Car(Vehicle):
    def __init__(self, model,rental_rate,days):
        super().__init__(model,rental_rate)
        self.days = days

    def __str__(self):
        return f'Vehicle Model: {self.model}, No of days: {self.days}'

    def calc_rent(self):
        return self.get_rate() * self.days