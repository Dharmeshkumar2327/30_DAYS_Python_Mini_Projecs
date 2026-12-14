# 📐 Shape Area Calculator — Python OOP Mini Project

A menu-driven command-line application that calculates the **area** and **perimeter** of geometric shapes, built to demonstrate core **Object-Oriented Programming** concepts in Python.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Tests](https://img.shields.io/badge/tests-pytest-orange)

---

## ✨ Features

- Calculate area & perimeter of **Circle, Rectangle, Square, Triangle**
- Input validation (negative numbers, text, impossible triangles)
- Keeps a **history** of all calculated shapes
- **Sort** shapes by area, find the **largest** shape, show **total area**
- **Save report** to a text file
- Unit tests with `pytest`

---

## 🧠 OOP Concepts Demonstrated

| Concept | Where it is used |
|---|---|
| **Abstract class** | `Shape(ABC)` with `@abstractmethod area()` / `perimeter()` |
| **Inheritance** | `Circle`, `Rectangle`, `Triangle` inherit `Shape` |
| **Multilevel inheritance** | `Shape → Rectangle → Square` |
| **`super()`** | Child constructors call the parent constructor |
| **Method overriding / Polymorphism** | Every shape has its own `area()` and `perimeter()` |
| **Class variable** | `Shape.count` – counts all shape objects |
| **Instance variable** | `self.name`, `self.length`, `self.width` |
| **Static method** | `Shape.validate_positive()`, `Triangle.is_valid()` |
| **Class method** | `from_string()` alternative constructors, `Shape.total_shapes()` |
| **Encapsulation** | Private `__radius` with `@property` getter/setter |
| **Operator overloading** | `__add__`, `__radd__`, `__lt__`, `__eq__`, `__len__`, `__str__` |
| **Composition** | `ShapeCalculator` *has* a list of shapes |
| **Exception handling** | `ValueError` for invalid inputs |

---

## 📁 Project Structure

```
shape-area-calculator/
├── shapes.py          # Shape classes (core OOP model)
├── calculator.py      # ShapeCalculator: history, report, save
├── main.py            # Menu-driven CLI (entry point)
├── tests/
│   └── test_shapes.py # Unit tests
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🧮 Formulas Used

| Shape | Area | Perimeter |
|---|---|---|
| Circle | π × r² | 2 × π × r |
| Rectangle | l × w | 2 × (l + w) |
| Square | a² | 4 × a |
| Triangle | √(s(s−a)(s−b)(s−c)), where s = (a+b+c)/2 *(Heron's formula)* | a + b + c |

---

## 🚀 How to Run

```bash
# 1. Clone the repository
git clone https://github.com/Dharmeshkumar2327/shape-area-calculator.git
cd shape-area-calculator

# 2. Run the app (no external libraries needed)
python main.py
```

### Run the tests (optional)

```bash
pip install -r requirements.txt
python -m pytest -v
```

---

## 🖥️ Sample Output

```
==========================================
        SHAPE AREA CALCULATOR
==========================================
 1. Circle
 2. Rectangle
 3. Square
 4. Triangle
 5. Show report (all shapes)
 6. Sort shapes by area
 7. Save report to file
 8. Clear history
 0. Exit
==========================================
Choose an option: 4
Enter three sides a,b,c (e.g. 3,4,5): 3,4,5

Result -> Triangle   | Area:       6.00 | Perimeter:    12.00

Choose an option: 5

----------------------------------------------------
                    SHAPE REPORT
----------------------------------------------------
 1. Circle     | Area:      78.54 | Perimeter:    31.42
 2. Rectangle  | Area:      24.00 | Perimeter:    20.00
 3. Triangle   | Area:       6.00 | Perimeter:    12.00
----------------------------------------------------
Shapes calculated : 3
Total area        : 108.54
Largest shape     : Circle (78.54)
----------------------------------------------------
```

---

## 💡 Quick Code Example

```python
from shapes import Circle, Rectangle, Square

r = Rectangle(4, 6)
s = Square(3)

print(r)          # Rectangle  | Area:      24.00 | Perimeter:    20.00
print(r + s)      # 33  -> combined area (operator overloading)
print(s < r)      # True -> compares areas
print(sorted([r, s, Circle(1)]))   # sorted by area
```

---

## 🔮 Future Enhancements

- Add more shapes (Ellipse, Trapezium, Parallelogram, Polygon)
- 3D shapes with volume & surface area (Cube, Sphere, Cylinder)
- GUI version using Tkinter
- Draw shapes using `turtle` or `matplotlib`
- Export report as CSV / PDF

---

## 👨‍💻 Author

**Dharmesh Kumar**
Senior Tech Instructor | Data Analyst

- GitHub: [@Dharmeshkumar2327](https://github.com/Dharmeshkumar2327)
- LinkedIn: [Dharmesh Kumar](https://www.linkedin.com/in/dharmesh-kumar-293a89235)

---

## 📄 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

⭐ If you found this project helpful, give it a star!
