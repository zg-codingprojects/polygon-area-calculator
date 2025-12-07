from math import sqrt


class Rectangle:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height

    def set_width(self, width) -> int:
        self.width = width

    def set_height(self, height) -> int:
        self.height = height

    def get_area(self) -> int:
        return self.width * self.height

    def get_perimeter(self) -> int:
        return 2 * (self.width + self.height)

    def get_diagonal(self) -> float:
        return sqrt(pow(self.width, 2) + pow(self.height, 2))

    def get_picture(self) -> str:
        if self.width > 50 or self.height > 50:
            return 'Too big for picture.'

        picture = ''
        for row in range(self.height):

            for column in range(self.width):

                picture += '*'

            picture += '\n'

        return picture

    def get_amount_inside(self, shape) -> int:
        return (self.width // shape.width) * (self. height // shape.height)

    def __str__(self):
        return f'{type(self).__name__}(width={self.width}, height={self.height})'


class Square(Rectangle):
    def __init__(self, side):
        self.width = side
        self.height = side
        self.side = side

    def set_width(self, side):
        self.width = side
        self.height = side
        self.side = side

    def set_height(self, side):
        self.width = side
        self.height = side
        self.side = side

    def set_side(self, side):
        self.width = side
        self.height = side
        self.side = side

    def __str__(self):
        return f'{type(self).__name__}(side={self.side})'




# TESTING

rect = Rectangle(10, 5)
print(rect.get_area())
rect.set_height(3)
print(rect.get_perimeter())
print(rect)
print(rect.get_picture())

sq = Square(9)
print(sq.get_area())
sq.set_side(4)
print(sq.get_diagonal())
print(sq)
print(sq.get_picture())

rect.set_height(8)
rect.set_width(16)
print(rect.get_amount_inside(sq))