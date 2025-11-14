from Vehicle_Rental.Bike import Bike
from Vehicle_Rental.Bus import Bus
from Vehicle_Rental.Car import Car

c1=Car("Tata Tigor",1000,20)
b1=Bus("Ashok Leyland Cheetah",3000,700,1000)
bike1=Bike("Apache",500,5)

print("*** CAR ***")
print(c1)
total=c1.calc_rent()
print(f'Total Rent for the Car {c1.model}: {total}\n')

print("*** BUS ***")
print(b1)
total=b1.calc_rent()
print(f'Total Rent for the Bus {b1.model}: {total}\n')

print("*** BIKE ***")
print(bike1)
total=bike1.calc_rent()
print(f'Total Rent for the Bike: {bike1.model}: {total}\n')