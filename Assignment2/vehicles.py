class Vehicle:
    def move(self):
        pass   # To be overridden by child classes


class Car(Vehicle):
    def move(self):
        return "Driving 🚗"


class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"


class Bicycle(Vehicle):
    def move(self):
        return "Pedaling 🚲"


# Example usage
if __name__ == "__main__":
    vehicles = [Car(), Plane(), Bicycle()]
    for v in vehicles:
        print(v.move())
