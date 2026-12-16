"""
Unit tests for the Parking Lot System.

Run:  python -m unittest discover tests -v

Author: Dharmesh Kumar
"""

import os
import tempfile
import unittest
from datetime import datetime, timedelta

from parking_lot import Bike, Car, Truck, ElectricCar, ParkingLot, Vehicle

START = datetime(2026, 12, 16, 9, 0)


class TestVehicle(unittest.TestCase):

    def test_valid_and_invalid_reg_no(self):
        self.assertTrue(Vehicle.is_valid_reg_no("KA01AB1234"))
        self.assertFalse(Vehicle.is_valid_reg_no("HELLO"))
        with self.assertRaises(ValueError):
            Car("123")

    def test_reg_no_is_cleaned(self):
        self.assertEqual(Car("ka 01 ab 1234").reg_no, "KA01AB1234")

    def test_from_string_returns_child_class(self):
        car = Car.from_string("KA05MH1111, Mahesh")
        self.assertIsInstance(car, Car)
        self.assertEqual(car.owner, "Mahesh")

    def test_fee_overriding(self):
        self.assertEqual(Bike("KA01AB0001").parking_fee(2), 40)
        self.assertEqual(Car("KA01AB0002").parking_fee(2), 80)
        self.assertEqual(Truck("KA01AB0003").parking_fee(2), 160 + 50)
        self.assertEqual(ElectricCar("KA01AB0004").parking_fee(2), 60)   # 80 - 25%

    def test_part_hour_rounds_up_and_minimum_one_hour(self):
        car = Car("KA01AB0005")
        self.assertEqual(car.parking_fee(0.1), 40)
        self.assertEqual(car.parking_fee(2.2), 120)

    def test_class_variable_counts_objects(self):
        before = Vehicle.total_vehicles
        Bike("KA01AB0006")
        Car("KA01AB0007")
        self.assertEqual(Vehicle.total_vehicles, before + 2)

    def test_equality_by_reg_no(self):
        self.assertEqual(Car("KA01AB0008", "A"), Car("KA01AB0008", "B"))


class TestParkingLot(unittest.TestCase):

    def setUp(self):
        self.lot = ParkingLot("Test Lot", small=1, medium=2, large=1)

    def test_create_class_method_split(self):
        lot = ParkingLot.create("X", 10)
        self.assertEqual(len(lot.slots), 10)
        self.assertEqual(lot.free_count("small"), 4)
        self.assertEqual(lot.free_count("medium"), 5)
        self.assertEqual(lot.free_count("large"), 1)

    def test_park_and_unpark(self):
        car = Car("KA02CD5678", "Shubham")
        ticket = self.lot.park(car, entry_time=START)
        self.assertIn(car, self.lot)
        self.assertEqual(len(self.lot), 1)
        self.assertEqual(ticket.slot.size, "medium")

        closed = self.lot.unpark("KA02CD5678", exit_time=START + timedelta(hours=3))
        self.assertEqual(closed.fee, 120)
        self.assertNotIn(car, self.lot)
        self.assertEqual(self.lot.revenue, 120)
        self.assertTrue(closed.slot.is_free)

    def test_lot_full(self):
        self.lot.park(Bike("KA01AB1111"))
        with self.assertRaises(RuntimeError):
            self.lot.park(Bike("KA01AB2222"))

    def test_duplicate_vehicle(self):
        self.lot.park(Car("KA01AB3333"))
        with self.assertRaises(ValueError):
            self.lot.park(Car("KA01AB3333"))

    def test_unpark_unknown(self):
        with self.assertRaises(KeyError):
            self.lot.unpark("KA09ZZ9999")

    def test_exit_before_entry(self):
        self.lot.park(Car("KA01AB4444"), entry_time=START)
        with self.assertRaises(ValueError):
            self.lot.unpark("KA01AB4444", exit_time=START - timedelta(hours=1))

    def test_top_payers_sorted(self):
        self.lot.park(Bike("KA01AB0011"), entry_time=START)
        self.lot.park(Truck("KA01AB0012"), entry_time=START)
        self.lot.park(Car("KA01AB0013"), entry_time=START)
        for reg in ("KA01AB0011", "KA01AB0012", "KA01AB0013"):
            self.lot.unpark(reg, exit_time=START + timedelta(hours=1))
        fees = [t.fee for t in self.lot.top_payers()]
        self.assertEqual(fees, sorted(fees, reverse=True))

    def test_export_history(self):
        self.lot.park(Car("KA01AB0021"), entry_time=START)
        self.lot.unpark("KA01AB0021", exit_time=START + timedelta(hours=2))
        path = os.path.join(tempfile.mkdtemp(), "history.csv")
        self.assertEqual(self.lot.export_history(path), 1)
        with open(path, encoding="utf-8") as f:
            self.assertEqual(len(f.readlines()), 2)   # header + 1 row


if __name__ == "__main__":
    unittest.main()
