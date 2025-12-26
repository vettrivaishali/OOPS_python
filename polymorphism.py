from typing import List
# base class
class Vehicle:
    def acceleration(self):
        print("The vehicle accelerates.")

    # subclasses overriding the method
class Car(Vehicle):
    def acceleration(self):
        print("Car speeds up smoothly on the road.")
class Train(Vehicle):
    def acceleration(self):
        print("Trains smoothly on the track.")
class Aeroplane(Vehicle):
    def acceleration(self):
        print("Aeroplane accelerate smoothly and takes off on the sky.")
vehicles:List[Vehicle] = [Car(), Train(), Aeroplane()]
for vehicle in vehicles:
    vehicle.acceleration()
