class Car(object):
    def __init__(self, year=None, model=None, fabrication=None):
        self.year = year
        self.model = model
        self.fabrication = fabrication

    def info(self):
        print(f"Year: {self.year}, Model: {self.model}, Fabrication: {self.fabrication}")


car_1 = Car(2020, "Toyota", "Japan")

car_2 = Car(fabrication="USA", year=2021, model="Honda")

car_1.info()
print("----------")
car_2.info()
print(car_1.year)

car_3 = Car()
car_3.info()
