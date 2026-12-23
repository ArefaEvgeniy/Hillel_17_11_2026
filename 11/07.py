class Car:
    total = 0

    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.increment_total()

    @classmethod
    def increment_total(cls):
        cls.total += 1


print(Car.total)
auto_1 = Car("Toyota", "Camry")
auto_2 = Car("Honda", "Civic")
auto_3 = Car("Ford", "Mustang")
print(Car.total)
print(auto_1.total)


class Truck(Car):
    total = 0

    def __init__(self, make, model, capacity):
        super().__init__(make, model)
        self.capacity = capacity


truck_1 = Truck("Volvo", "FH16", 20)
truck_2 = Truck("Scania", "R500", 25)
print(Car.total)
print(Truck.total)
