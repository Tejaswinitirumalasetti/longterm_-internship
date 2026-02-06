class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        
    def move(self):
        pass
    
class Car(Vehicle):
    def __init__(self, brand, model, fuel_type):
        super().__init__(brand, model)
        self.fuel_type = fuel_type
        
    def move(self):
        return "Car is driving on the road"
    
class Plane(Vehicle):
    def __init__(self, brand, model, max_altitude):
        super().__init__(brand, model)
        self.max_altitude = max_altitude
        
    def move(self):
        return f"Plane is flying at {self.max_altitude} feet"
    
class Boat(Vehicle):
    def __init__(self, brand, model, capacity):
        super().__init__(brand, model)
        self.capacity = capacity
        
    def move(self):
        return f"Boat is sailing with {self.capacity} passengers"
    
class Drone(Vehicle):
    def __init__(self, brand, model, battery):
        super().__init__(brand, model)
        self.battery = battery
        
    def move(self):
        if self.battery > 20:
            return "Drone is hovering"
        else:
            return "Drone battery low, cannot fly"
        
car = Car("Toyota", "Corolla", "Petrol")
plane = Plane("Boeing", "747", 35000)
boat = Boat("Yamaha", "FX Cruiser", 8)
drone = Drone("DJI", "Mavic Pro", 15 )

print(car.move())
print(plane.move())
print(boat.move())
print(drone.move())