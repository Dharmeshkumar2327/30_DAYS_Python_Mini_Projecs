"""
main.py
-------
Menu-driven Parking Lot System.

Run:
    python main.py          -> interactive menu
    python main.py --demo   -> automatic demo (no typing needed)

Author: Dharmesh Kumar
GitHub: https://github.com/Dharmeshkumar2327
"""

import sys
from datetime import datetime, timedelta

from parking_lot import ParkingLot, Vehicle, VEHICLE_TYPES, Bike, Car, Truck, ElectricCar


MENU = """
========== QUAD PARKING ==========
 1. Park a vehicle
 2. Exit a vehicle (pay & receipt)
 3. Find a vehicle
 4. Show parking status
 5. Show rates
 6. Top 3 payers today
 7. Export history to CSV
 0. Quit
=================================="""


def ask(prompt):
    return input(prompt).strip()


def park_vehicle(lot):
    kind = ask("Vehicle type (bike / car / truck / ev): ").lower()
    if kind not in VEHICLE_TYPES:
        print("Unknown vehicle type.")
        return
    reg_no = ask("Registration number (e.g. KA01AB1234): ")
    owner = ask("Owner name: ") or "Unknown"
    try:
        vehicle = VEHICLE_TYPES[kind](reg_no, owner)
        ticket = lot.park(vehicle)
        print(f"Parked! Ticket {ticket.ticket_no} - go to slot {ticket.slot.slot_id}")
    except (ValueError, RuntimeError) as err:
        print("Error:", err)


def exit_vehicle(lot):
    reg_no = ask("Registration number: ")
    ticket = lot.find(reg_no)
    if ticket is None:
        print("That vehicle is not parked here.")
        return
    # Classroom helper: pretend some hours have passed so the fee is not always the minimum
    hours = ask("Hours parked (press Enter to use the real clock): ")
    exit_time = None
    if hours:
        try:
            exit_time = ticket.entry_time + timedelta(hours=float(hours))
        except ValueError:
            print("Please type a number like 2 or 3.5")
            return
    ticket = lot.unpark(reg_no, exit_time)
    print(ticket.receipt())


def find_vehicle(lot):
    ticket = lot.find(ask("Registration number: "))
    print(ticket if ticket else "Not found.")


def show_rates():
    print("\nRates:")
    for cls in (Bike, Car, Truck, ElectricCar):
        print("  -", describe_class(cls))


def describe_class(cls):
    # describe() is an instance method, so we make a sample object to call it
    sample = cls("KA01AA0000", "sample")
    Vehicle.total_vehicles -= 1          # don't count the sample vehicle
    return sample.describe()


def top_payers(lot):
    tickets = lot.top_payers()
    if not tickets:
        print("No vehicles have exited yet.")
    for t in tickets:
        print(" ", t)


def export(lot):
    path = ask("File name [parking_history.csv]: ") or "parking_history.csv"
    count = lot.export_history(path)
    print(f"Saved {count} tickets to {path}")


def run_menu():
    lot = ParkingLot.create("Quad Parking", total_slots=10)
    actions = {
        "1": lambda: park_vehicle(lot),
        "2": lambda: exit_vehicle(lot),
        "3": lambda: find_vehicle(lot),
        "4": lambda: print(lot.status()),
        "5": show_rates,
        "6": lambda: top_payers(lot),
        "7": lambda: export(lot),
    }
    while True:
        print(MENU)
        choice = ask("Choose an option: ")
        if choice == "0":
            print(f"Goodbye! Total revenue: Rs {lot.revenue}")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid option, try again.")


def run_demo():
    """A scripted run that shows every feature - useful in class."""
    print("Creating a lot with 10 slots using the class method ParkingLot.create()")
    lot = ParkingLot.create("Quad Parking", total_slots=10)
    print(lot.status())

    morning = datetime.now().replace(hour=9, minute=0, second=0, microsecond=0)

    vehicles = [
        Bike("KA01AB1234", "Aman"),
        Car("KA02CD5678", "Shubham"),
        ElectricCar("KA03EV4321", "Ziya", battery_kwh=60),
        Truck("KA04TR9999", "Pranav"),
        Car.from_string("KA05MH1111, Mahesh"),       # class method
    ]

    print("\n--- Parking vehicles ---")
    for v in vehicles:
        t = lot.park(v, entry_time=morning)
        print(f"{v}  ->  slot {t.slot.slot_id}, ticket {t.ticket_no}")

    print(f"\nlen(lot) = {len(lot)}   |   vehicles[1] in lot = {vehicles[1] in lot}")
    print(f"Vehicle.total_vehicles (class variable) = {Vehicle.total_vehicles}")

    print("\n--- Trying to park a duplicate ---")
    try:
        lot.park(Car("KA02CD5678", "Someone"))
    except ValueError as err:
        print("Error:", err)

    print("\n--- Vehicles leave (same 3.5 hours each, different fees = overriding) ---")
    for v in vehicles[:4]:
        t = lot.unpark(v.reg_no, exit_time=morning + timedelta(hours=3.5))
        print(f"{v.__class__.__name__:<12} {v.reg_no}  pays Rs {t.fee}")

    print("\nOne full receipt:")
    print(lot.history[-1].receipt())

    print("\nTop payers (sorted with Ticket.__lt__):")
    for t in lot.top_payers():
        print(" ", t)

    print(lot.status())


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        run_menu()
