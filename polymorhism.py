

class Vehicle:
    """Base class for all vehicles"""
    def __init__(self, name):
        self.name = name
    
    def move(self):
        """Base move method - will be overridden"""
        print(f"{self.name} is moving...")

class Car(Vehicle):
    """Car class with specific move implementation"""
    def __init__(self, name, fuel_type):
        super().__init__(name)
        self.fuel_type = fuel_type
    
    def move(self):
        print(f"🚗 {self.name} is driving on the road!")
    
    def honk(self):
        print(f"🔊 {self.name} goes BEEP BEEP!")

class Plane(Vehicle):
    """Plane class with specific move implementation"""
    def __init__(self, name, altitude):
        super().__init__(name)
        self.altitude = altitude
    
    def move(self):
        print(f"✈️ {self.name} is flying at {self.altitude} feet!")
    
    def take_off(self):
        print(f"🛫 {self.name} is taking off!")

class Boat(Vehicle):
    """Boat class with specific move implementation"""
    def __init__(self, name, boat_type):
        super().__init__(name)
        self.boat_type = boat_type
    
    def move(self):
        print(f"⛵ {self.name} is sailing on the water!")
    
    def anchor(self):
        print(f"⚓ {self.name} has dropped anchor!")

class Bicycle(Vehicle):
    """Bicycle class with specific move implementation"""
    def __init__(self, name, gear_count):
        super().__init__(name)
        self.gear_count = gear_count
    
    def move(self):
        print(f"🚴 {self.name} is pedaling down the path!")


if __name__ == "__main__":
    print("🎭 ASSIGNMENT 2: POLYMORPHISM ")
    print("=" * 40)
    

    vehicles = [
        Car("Tesla Model 3", "Electric"),
        Plane("Boeing 747", 35000),
        Boat("Sailboat", "Yacht"),
        Bicycle("Mountain Bike", 21)
    ]
 
    print("🚀 All vehicles moving:")
    for vehicle in vehicles:
        vehicle.move()
    
    print("\n📋 Individual vehicle actions:")
    vehicles[0].honk()  
    vehicles[1].take_off()  
    vehicles[2].anchor()  
    
    print("\n✅ Assignment 2 completed!")