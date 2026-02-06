class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        
    def move(self):
        print("sail")
        
class Boat:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        
    def move(self):
        print("Fly")
    
    
        
car1 = Car("Ford", "Mustang") 
boat1 = Boat("Ibiza", "Touring 20")

for x in (car1, boat1):
    x.move()