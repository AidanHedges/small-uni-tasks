
class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h 
    def area(self):
        return self.w * self.h

class Triangle:
    def __init__(self, b, h):
        self.b = b
        self. h = h
    def area(self):
        return self.b * self.h / 2

for s in [Rectangle(3, 4), Triangle(3, 4)]:
    print(s.area())