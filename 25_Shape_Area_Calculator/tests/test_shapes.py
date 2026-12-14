"""
Unit tests for the Shape Area Calculator.
Run:  python -m pytest -v
"""

import math
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shapes import Shape, Circle, Rectangle, Square, Triangle  # noqa: E402
from calculator import ShapeCalculator  # noqa: E402


def test_circle():
    c = Circle(5)
    assert math.isclose(c.area(), 78.5398, rel_tol=1e-4)
    assert math.isclose(c.perimeter(), 31.4159, rel_tol=1e-4)


def test_rectangle():
    r = Rectangle(4, 6)
    assert r.area() == 24
    assert r.perimeter() == 20


def test_square_inherits_rectangle():
    s = Square(3)
    assert isinstance(s, Rectangle)
    assert s.area() == 9
    assert s.name == "Square"


def test_triangle_heron():
    t = Triangle(3, 4, 5)
    assert math.isclose(t.area(), 6.0)
    assert t.perimeter() == 12


def test_invalid_triangle():
    with pytest.raises(ValueError):
        Triangle(1, 2, 10)


@pytest.mark.parametrize("bad", [0, -3, "abc"])
def test_negative_or_bad_values(bad):
    with pytest.raises(ValueError):
        Circle(bad)


def test_from_string():
    assert Rectangle.from_string("4,6").area() == 24
    assert Triangle.from_string("3,4,5").area() == 6.0


def test_cannot_create_abstract_shape():
    with pytest.raises(TypeError):
        Shape("Generic")


def test_operator_overloading():
    r, s = Rectangle(4, 6), Square(3)
    assert r + s == 33
    assert s < r
    assert Rectangle(2, 8) == Square(4)


def test_private_radius_and_setter():
    c = Circle(2)
    c.radius = 3
    assert c.radius == 3
    with pytest.raises(ValueError):
        c.radius = -1


def test_class_variable_counts_objects():
    before = Shape.total_shapes()
    Circle(1)
    Square(2)
    assert Shape.total_shapes() == before + 2


def test_calculator(tmp_path):
    calc = ShapeCalculator()
    calc.add(Rectangle(4, 6))
    calc.add(Square(3))
    assert len(calc) == 2
    assert calc.total_area() == 33
    assert calc.largest().name == "Rectangle"
    assert [s.name for s in calc.sorted_by_area()] == ["Square", "Rectangle"]
    path = calc.save(tmp_path / "report.txt")
    assert "SHAPE REPORT" in open(path, encoding="utf-8").read()
