# Parent class/ Super class
class Vehicle :
    def __init__(self, name , max_speed, mileage) :
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

# Child class/ Sub class
class Bus(Vehicle):       
    def __init__(self, name, max_speed, mileage, Engine ) : 
        Vehicle.__init__(self, name, max_speed, mileage)
        self.Engine = Engine

    def display(self):
        print("Name:", self.name, "Max Speed:", self.max_speed, "Mileage:", self.mileage, "Engine:", self.Engine)

obj = Bus("School Bus", 100,20,"v8")
obj.display()