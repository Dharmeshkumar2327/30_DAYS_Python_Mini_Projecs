"""
main.py
-------
Menu-driven command-line app for the Shape Area Calculator.
Run:  python main.py

Author: Dharmesh Kumar
"""

from shapes import Shape, Circle, Rectangle, Square, Triangle
from calculator import ShapeCalculator

# Maps menu choice -> (class, prompt). Adding a new shape = one new line here.
SHAPES = {
    "1": (Circle,    "Enter radius (e.g. 5): "),
    "2": (Rectangle, "Enter length,width (e.g. 4,6): "),
    "3": (Square,    "Enter side (e.g. 3): "),
    "4": (Triangle,  "Enter three sides a,b,c (e.g. 3,4,5): "),
}

MENU = """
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
=========================================="""


def create_shape(choice):
    cls, prompt = SHAPES[choice]
    text = input(prompt).strip()
    return cls.from_string(text)  # @classmethod alternative constructor


def main():
    calc = ShapeCalculator()

    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()

        if choice in SHAPES:
            try:
                shape = calc.add(create_shape(choice))
                print("\nResult ->", shape)
            except ValueError as err:
                print(f"\n[Error] Invalid input: {err}")

        elif choice == "5":
            print("\n" + calc.report())

        elif choice == "6":
            if len(calc) == 0:
                print("\nNo shapes yet.")
            else:
                print("\nShapes (smallest -> largest area):")
                for shape in calc.sorted_by_area():
                    print("  ", shape)

        elif choice == "7":
            if len(calc) == 0:
                print("\nNothing to save yet.")
            else:
                print(f"\nReport saved to {calc.save()}")

        elif choice == "8":
            calc.clear()
            print("\nHistory cleared.")

        elif choice == "0":
            print(f"\nTotal shape objects created this session: "
                  f"{Shape.total_shapes()}")
            print("Thank you for using Shape Area Calculator!")
            break

        else:
            print("\nInvalid option, please try again.")


if __name__ == "__main__":
    main()
