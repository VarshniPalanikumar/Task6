from Vehicle_Rental.Vehicle import Vehicle


class Bus(Vehicle):
    def __init__(self,model,rental_rate,distance,charge):
        super().__init__(model,rental_rate)
        self.distance=distance
        self.charge=charge

    def __str__(self):
        return f'Vehicle Model: {self.model}, Distance covered in KMs: {self.distance}'

    def calc_rent(self):
        return self.get_rate() *self.distance + self.charge
