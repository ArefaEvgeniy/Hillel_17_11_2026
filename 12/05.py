class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        print(f"Engine with {self.horsepower} HP started.")

    def stop(self):
        print("Engine stopped.")


class Car:
    def __init__(self, make, model, engine):
        self.make = make
        self.model = model
        self.engine = engine

    def start(self):
        print(f"{self.make} {self.model} is starting.")
        self.engine.start()

    def stop(self):
        print(f"{self.make} {self.model} is stopping.")
        self.engine.stop()


engine = Engine(300)
car_1 = Car("Toyota", "Supra", engine)
car_1.start()
