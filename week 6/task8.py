class Rectangle:
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side: float):
        super().__init__(side, side)
        self.side = side


rectangle = Rectangle(4, 7)
square = Square(5)
print(f"Rectangle area: {rectangle.area()}")
print(f"Square area: {square.area()}")
