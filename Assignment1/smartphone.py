# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"


# Child class (Smartphone inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # Call parent constructor
        self.__storage = storage         # Private (encapsulation)
        self.battery = battery
    
    def call(self, contact):
        return f"Calling {contact}... 📞"
    
    def charge(self, amount):
        self.battery += amount
        return f"Battery charged to {self.battery}%"
    
    # Encapsulation: control access to storage
    def get_storage(self):
        return f"Storage: {self.__storage}GB"
    
    def upgrade_storage(self, extra):
        self.__storage += extra
        return f"Storage upgraded to {self.__storage}GB"


# Example usage
if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "S24", 256, 80)
    print(phone1.device_info())
    print(phone1.call("Winnie"))
    print(phone1.get_storage())
    print(phone1.charge(15))
