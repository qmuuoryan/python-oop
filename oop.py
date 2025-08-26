

class Device:
    """Base class for all electronic devices"""
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.is_on = False
    
    def power_on(self):
        self.is_on = True
        print(f"{self.brand} {self.model} is now ON")
    
    def power_off(self):
        self.is_on = False
        print(f"{self.brand} {self.model} is now OFF")

class Smartphone(Device):
    """Smartphone class inheriting from Device"""
    def __init__(self, brand, model, storage, battery_life):
        super().__init__(brand, model)  
        self.storage = storage
        self.battery_life = battery_life
        self.apps_installed = []
        self._contacts = []  
    
    def install_app(self, app_name):
        """Method to install apps"""
        self.apps_installed.append(app_name)
        print(f"📱 {app_name} installed successfully!")
    
    def make_call(self, contact):
        """Method to make calls"""
        if self.is_on:
            print(f"📞 Calling {contact}...")
        else:
            print("❌ Please turn on the phone first!")
    
    def add_contact(self, name, number):
        """Encapsulated method to add contacts"""
        self._contacts.append({"name": name, "number": number})
        print(f"👤 Contact {name} added!")
    
    def get_info(self):
        """Method to display phone info"""
        return f"📱 {self.brand} {self.model} - {self.storage}GB, {self.battery_life}h battery"

class Laptop(Device):
    """Laptop class inheriting from Device"""
    def __init__(self, brand, model, ram, processor):
        super().__init__(brand, model)
        self.ram = ram
        self.processor = processor
    
    def run_program(self, program):
        if self.is_on:
            print(f"💻 Running {program}...")
        else:
            print("❌ Please turn on the laptop first!")
    
    def get_specs(self):
        return f"💻 {self.brand} {self.model} - {self.ram} RAM, {self.processor}"


if __name__ == "__main__":
    print("🏗️ ASSIGNMENT 1: CLASS DESIGN")
    print("=" * 40)
    
    
    iphone = Smartphone("Apple", "iPhone 15", 128, 20)
    samsung = Smartphone("Samsung", "Galaxy S24", 256, 24)
    
    
    print(iphone.get_info())
    iphone.power_on()
    iphone.install_app("Instagram")
    iphone.install_app("WhatsApp")
    iphone.add_contact("John Doe", "555-1234")
    iphone.make_call("John Doe")
    
    print("\n" + "-" * 30)
    
   
    laptop = Laptop("Dell", "XPS 13", "16GB", "Intel i7")
    print(laptop.get_specs())
    laptop.power_on()
    laptop.run_program("Visual Studio Code")
    
    print("\n✅ Assignment 1 completed!")