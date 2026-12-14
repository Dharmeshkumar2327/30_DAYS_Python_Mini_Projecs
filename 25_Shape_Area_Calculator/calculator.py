"""
calculator.py
-------------
ShapeCalculator keeps a history of shapes (composition: a calculator HAS shapes)
and can summarise, sort and save them to a file.

Author: Dharmesh Kumar
"""

from datetime import datetime


class ShapeCalculator:
    def __init__(self):
        self.history = []  # list of Shape objects

    def add(self, shape):
        self.history.append(shape)
        return shape

    def __len__(self):
        """len(calculator) -> number of shapes calculated."""
        return len(self.history)

    def total_area(self):
        return round(sum(self.history), 2) if self.history else 0

    def largest(self):
        return max(self.history) if self.history else None

    def sorted_by_area(self):
        return sorted(self.history)  # uses Shape.__lt__

    def clear(self):
        self.history.clear()

    def report(self):
        if not self.history:
            return "No shapes calculated yet."
        line = "-" * 52
        rows = [line, f"{'SHAPE REPORT':^52}", line]
        for i, shape in enumerate(self.history, start=1):
            rows.append(f"{i:>2}. {shape}")
        rows += [
            line,
            f"Shapes calculated : {len(self)}",
            f"Total area        : {self.total_area():.2f}",
            f"Largest shape     : {self.largest().name} "
            f"({self.largest().area():.2f})",
            line,
        ]
        return "\n".join(rows)

    def save(self, filename="shape_report.txt"):
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Generated on {datetime.now():%d-%m-%Y %H:%M}\n")
            f.write(self.report() + "\n")
        return filename
