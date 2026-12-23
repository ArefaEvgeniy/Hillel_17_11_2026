class Point(object):
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __add__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return Point(self.x + other.x, self.y + other.y)

    def distance_from_origin(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5


if __name__ == "__main__":
    point_1 = Point(3, 4)
    point_2 = Point()

    print(point_1.distance_from_origin())
    print(point_1)
    print(point_2)

    point_3 = Point(3, 4)
    print(point_1 == point_3)
    print(point_1.__eq__(point_3))

    print(point_1 != point_3)

    point_4 = Point()
    point_4.x = point_1.x + point_3.x
    point_4.y = point_1.y + point_3.y
    print(point_4)

    point_5 = point_1 + point_3
    print(point_5)
