"""Parking Lot System - an OOP mini project in Python by Dharmesh Kumar."""

from .vehicle import Vehicle, Bike, Car, Truck, ElectricCar, VEHICLE_TYPES
from .slot import ParkingSlot
from .ticket import Ticket
from .parking_lot import ParkingLot

__all__ = ["Vehicle", "Bike", "Car", "Truck", "ElectricCar", "VEHICLE_TYPES",
           "ParkingSlot", "Ticket", "ParkingLot"]
__version__ = "1.0.0"
__author__ = "Dharmesh Kumar"
