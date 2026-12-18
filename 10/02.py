class Car(object):
    year = None
    model = None
    fabrication = None

    def info(self):
        print(f"Year: {self.year}, Model: {self.model}, Fabrication: {self.fabrication}")


car_1 = Car()
car_1.year = 2020
car_1.model = "Toyota"
car_1.fabrication = "Japan"

car_2 = Car()
car_2.year = 2021
car_2.model = "Honda"
car_2.fabrication = "USA"

car_1.info()
print("----------")
car_2.info()
print(car_1.year)

car_3 = Car()
car_3.info()
car_3.fixed = True

print(car_1.__dict__)
print(car_2.__dict__)
print(car_3.__dict__)
print(Car.__dict__)
