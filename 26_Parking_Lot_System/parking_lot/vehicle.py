"""
vehicle.py
----------
Vehicle classes for the Parking Lot System.

OOP concepts shown here:
    * Class variable vs instance variable  (Vehicle.total_vehicles vs self.reg_no)
    * Inheritance                          (Bike, Car, Truck -> Vehicle)
    * Multi-level inheritance + super()    (ElectricCar -> Car -> Vehicle)
    * Method overriding                    (parking_fee(), describe())
    * @staticmethod                        (Vehicle.is_valid_reg_no)
    * @classmethod                         (Vehicle.from_string)
    * Operator overloading                 (__str__, __repr__, __eq__, __hash__)

Author: Dharmesh Kumar
"""

import math
import re


class Vehicle:
    """Parent class for every vehicle that can enter the parking lot."""

    # ---- Class variables (shared by ALL vehicles) ----
    total_vehicles = 0          # how many vehicle objects have been created
    size = "generic"            # slot size this vehicle needs
    rate_per_hour = 0           # parking rate in rupees

    # Indian number plate pattern, e.g. KA01AB1234 or KA01A1234
    REG_PATTERN = re.compile(r"^[A-Z]{2}\d{1,2}[A-Z]{1,3}\d{4}$")

    def __init__(self, reg_no, owner="Unknown"):
        reg_no = reg_no.replace(" ", "").replace("-", "").upper()
        if not Vehicle.is_valid_reg_no(reg_no):
            raise ValueError(f"Invalid registration number: {reg_no}")

        # ---- Instance variables (different for each vehicle) ----
        self.reg_no = reg_no
        self.owner = owner

        Vehicle.total_vehicles += 1

    # ------------------------------------------------------------------
    # Static method: does not need the object (self) or the class (cls)
    # ------------------------------------------------------------------
    @staticmethod
    def is_valid_reg_no(reg_no):
        """Return True if reg_no looks like an Indian number plate."""
        return bool(Vehicle.REG_PATTERN.match(reg_no))

    # ------------------------------------------------------------------
    # Class method: an alternative way to create an object
    # ------------------------------------------------------------------
    @classmethod
    def from_string(cls, text):
        """
        Create a vehicle from text like "KA01AB1234,Aman".
        Works for every child class: Car.from_string(...) returns a Car.
        """
        parts = [p.strip() for p in text.split(",")]
        if len(parts) == 1:
            return cls(parts[0])
        return cls(parts[0], parts[1])

    # ------------------------------------------------------------------
    # Methods that child classes override
    # ------------------------------------------------------------------
    def parking_fee(self, hours):
        """Fee = rate x hours. Part of an hour is charged as a full hour (minimum 1 hour)."""
        billable_hours = max(1, math.ceil(hours))
        return billable_hours * self.rate_per_hour

    def describe(self):
        return f"{self.__class__.__name__} ({self.size} slot, Rs {self.rate_per_hour}/hr)"

    # ------------------------------------------------------------------
    # Operator overloading / magic methods
    # ------------------------------------------------------------------
    def __str__(self):
        return f"{self.__class__.__name__} {self.reg_no} - owner: {self.owner}"

    def __repr__(self):
        return f"{self.__class__.__name__}('{self.reg_no}', '{self.owner}')"

    def __eq__(self, other):
        """Two vehicles are the same if their number plates match."""
        return isinstance(other, Vehicle) and self.reg_no == other.reg_no

    def __hash__(self):
        return hash(self.reg_no)


class Bike(Vehicle):
    size = "small"
    rate_per_hour = 20


class Car(Vehicle):
    size = "medium"
    rate_per_hour = 40


class Truck(Vehicle):
    size = "large"
    rate_per_hour = 80
    HEAVY_VEHICLE_CHARGE = 50   # one-time extra charge

    def parking_fee(self, hours):
        """Overriding: normal fee + a flat heavy-vehicle charge."""
        return super().parking_fee(hours) + Truck.HEAVY_VEHICLE_CHARGE

    def describe(self):
        return super().describe() + f" + Rs {Truck.HEAVY_VEHICLE_CHARGE} heavy-vehicle charge"


class ElectricCar(Car):
    """Multi-level inheritance: ElectricCar -> Car -> Vehicle."""

    DISCOUNT = 0.25             # 25% green discount

    def __init__(self, reg_no, owner="Unknown", battery_kwh=40):
        super().__init__(reg_no, owner)     # reuse the parent's __init__
        self.battery_kwh = battery_kwh      # extra instance variable

    def parking_fee(self, hours):
        """Overriding: Car fee minus the green discount."""
        normal_fee = super().parking_fee(hours)
        return round(normal_fee * (1 - ElectricCar.DISCOUNT))

    def describe(self):
        return super().describe() + f" - {int(ElectricCar.DISCOUNT * 100)}% EV discount"


# Map menu choices / text to classes (used by the CLI and the class method in ParkingLot)
VEHICLE_TYPES = {
    "bike": Bike,
    "car": Car,
    "truck": Truck,
    "ev": ElectricCar,
}
