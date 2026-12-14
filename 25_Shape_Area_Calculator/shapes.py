"""
shapes.py
---------
Core OOP model for the Shape Area Calculator.

Concepts demonstrated:
    - Abstract base class (abc)          -> Shape
    - Inheritance & super()              -> Circle, Rectangle, Square, Triangle
    - Method overriding (polymorphism)   -> area(), perimeter(), __str__()
    - Class variables vs instance vars   -> Shape.count, self.name
    - @staticmethod                      -> Shape.validate_positive()
    - @classmethod                       -> from_string() alternative constructors
    - Operator overloading               -> __add__, __lt__, __eq__
    - Encapsulation (private attribute)  -> self.__radius with @property

Author: Dharmesh Kumar
"""

from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """Abstract parent class for every shape."""

    count = 0  # class variable: shared by ALL shape objects

    def __init__(self, name):
        self.name = name  # instance variable: unique to each object
        Shape.count += 1

    # ---------- abstract methods (every child MUST override) ----------
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    # ---------- static method: utility, needs no object/class ----------
    @staticmethod
    def validate_positive(**values):
        """Raise ValueError if any given dimension is not a positive number."""
        for label, value in values.items():
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                raise ValueError(f"{label} must be a number, got {value!r}")
            if value <= 0:
                raise ValueError(f"{label} must be greater than 0, got {value}")

    # ---------- class method: works on the class itself ----------
    @classmethod
    def total_shapes(cls):
        return cls.count

    # ---------- operator overloading ----------
    def __add__(self, other):
        """shape1 + shape2  -> combined area (float)."""
        if isinstance(other, Shape):
            return round(self.area() + other.area(), 2)
        if isinstance(other, (int, float)):
            return round(self.area() + other, 2)
        return NotImplemented

    def __radd__(self, other):
        """Allows sum([shape1, shape2, ...])."""
        return self.__add__(other)

    def __lt__(self, other):
        """shape1 < shape2  -> compares areas (enables sorted())."""
        return self.area() < other.area()

    def __eq__(self, other):
        if not isinstance(other, Shape):
            return NotImplemented
        return math.isclose(self.area(), other.area())

    def __str__(self):
        return (f"{self.name:<10} | Area: {self.area():>10.2f} | "
                f"Perimeter: {self.perimeter():>8.2f}")


class Circle(Shape):
    def __init__(self, radius):
        Shape.validate_positive(radius=radius)
        super().__init__("Circle")
        self.__radius = radius  # private (name-mangled) attribute

    @property
    def radius(self):
        return self.__radius

    @radius.setter
    def radius(self, value):
        Shape.validate_positive(radius=value)
        self.__radius = value

    def area(self):
        return math.pi * self.__radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.__radius

    @classmethod
    def from_string(cls, text):
        """Circle.from_string('5') -> Circle(5.0)"""
        return cls(float(text))


class Rectangle(Shape):
    def __init__(self, length, width):
        Shape.validate_positive(length=length, width=width)
        super().__init__("Rectangle")
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    @classmethod
    def from_string(cls, text):
        """Rectangle.from_string('4,6') -> Rectangle(4.0, 6.0)"""
        length, width = map(float, text.split(","))
        return cls(length, width)


class Square(Rectangle):
    """Multilevel inheritance: Shape -> Rectangle -> Square."""

    def __init__(self, side):
        super().__init__(side, side)  # reuse Rectangle's logic
        self.name = "Square"          # override the name

    @classmethod
    def from_string(cls, text):
        return cls(float(text))


class Triangle(Shape):
    def __init__(self, a, b, c):
        Shape.validate_positive(side_a=a, side_b=b, side_c=c)
        if not Triangle.is_valid(a, b, c):
            raise ValueError(f"Sides {a}, {b}, {c} cannot form a triangle")
        super().__init__("Triangle")
        self.a, self.b, self.c = a, b, c

    @staticmethod
    def is_valid(a, b, c):
        """Triangle inequality: sum of any two sides > third side."""
        return a + b > c and a + c > b and b + c > a

    def area(self):
        """Heron's formula."""
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        return self.a + self.b + self.c

    @classmethod
    def from_string(cls, text):
        """Triangle.from_string('3,4,5') -> Triangle(3.0, 4.0, 5.0)"""
        a, b, c = map(float, text.split(","))
        return cls(a, b, c)
