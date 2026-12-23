from f01 import Point


class Circle(Point):
    def __init__(self, x=0, y=0, radius=1):
        super().__init__(x, y)
        self.radius = radius

    def __str__(self):
        return f"Circle({self.x}, {self.y}, {self.radius})"

    def __len__(self):
        return self.radius * 2


circle_1 = Circle(1, 2, 3)
print(circle_1)
print(circle_1.distance_from_origin())

print(len(circle_1))
# circle_1.__len__()
# circle_1.__str__()
