# 🅿️ Parking Lot System — Python OOP Mini Project

A menu-driven **Parking Lot Management System** written in pure Python.
It is built to show **Object-Oriented Programming (OOP)** concepts in a real-life example.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Tests](https://img.shields.io/badge/tests-15%20passing-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

---

## ✨ Features

- Park **Bikes, Cars, Trucks and Electric Cars** in the right size slot (small / medium / large)
- Automatic slot allocation and **ticket generation** (T0001, T0002, …)
- **Fee calculation per vehicle type**, with part-hours charged as full hours
  - Truck: extra heavy-vehicle charge · Electric Car: 25% green discount
- Validates **Indian number plates** (e.g. `KA01AB1234`)
- Printable **receipt** when a vehicle exits
- Live **parking status** board and total revenue
- **Top payers** report
- **Export history to CSV** (open it in Excel)
- 15 **unit tests**; no external libraries needed

---

## 🧠 OOP Concepts Used

| Concept | Where in the code |
|---|---|
| Class & Object | `Vehicle`, `ParkingSlot`, `Ticket`, `ParkingLot` |
| Instance variables | `self.reg_no`, `self.owner`, `self.vehicle` |
| Class variables | `Vehicle.total_vehicles`, `rate_per_hour`, `Ticket._next_number` |
| Inheritance | `Bike`, `Car`, `Truck` → `Vehicle` |
| Multi-level inheritance | `ElectricCar` → `Car` → `Vehicle` |
| `super()` | `ElectricCar.__init__`, `Truck.parking_fee` |
| Method overriding | `parking_fee()` and `describe()` in each child class |
| Polymorphism | `ticket.close()` calls `vehicle.parking_fee()`, which runs differently for each vehicle |
| `@staticmethod` | `Vehicle.is_valid_reg_no()`, `Ticket.hours_between()` |
| `@classmethod` | `Vehicle.from_string()`, `ParkingLot.create()` |
| `@property` | `slot.is_free`, `ticket.is_closed`, `lot.revenue` |
| Operator overloading | `__str__`, `__repr__`, `__eq__`, `__hash__`, `__lt__`, `__len__`, `__contains__` |
| Encapsulation | Slot and ticket logic kept inside their own classes |
| Exception handling | `ValueError`, `RuntimeError`, `KeyError` for wrong input |

---

## 📁 Project Structure

```
parking-lot-system/
├── parking_lot/
│   ├── __init__.py       # package exports
│   ├── vehicle.py        # Vehicle, Bike, Car, Truck, ElectricCar
│   ├── slot.py           # ParkingSlot
│   ├── ticket.py         # Ticket + receipt
│   └── parking_lot.py    # ParkingLot (park, unpark, reports, CSV export)
├── tests/
│   └── test_parking_lot.py
├── main.py               # menu program + demo mode
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🚀 How to Run

```bash
# 1. Clone the repository
git clone https://github.com/Dharmeshkumar2327/parking-lot-system.git
cd parking-lot-system

# 2. Run the interactive menu
python main.py

# 3. Or watch the automatic demo
python main.py --demo

# 4. Run the tests
python -m unittest discover tests -v
```

> Needs Python 3.8 or newer. No `pip install` required.

---

## 💰 Parking Rates

| Vehicle | Slot | Rate | Extra |
|---|---|---|---|
| Bike | Small | ₹20 / hr | — |
| Car | Medium | ₹40 / hr | — |
| Electric Car | Medium | ₹40 / hr | 25% discount |
| Truck | Large | ₹80 / hr | + ₹50 heavy-vehicle charge |

Minimum charge is 1 hour, and part of an hour is charged as a full hour.

---

## 🖥️ Sample Output

```
--- Vehicles leave (same 3.5 hours each, different fees = overriding) ---
Bike         KA01AB1234  pays Rs 80
Car          KA02CD5678  pays Rs 160
ElectricCar  KA03EV4321  pays Rs 120
Truck        KA04TR9999  pays Rs 370

========================================
        QUAD PARKING - RECEIPT
========================================
Ticket No : T0004
Vehicle   : Truck KA04TR9999
Owner     : Pranav
Slot      : L-01
Entry     : 16-12-2026 09:00
Exit      : 16-12-2026 12:30
Duration  : 3.50 hr
Amount    : Rs 370
========================================
```

---

## 🧩 Class Diagram

```
                 Vehicle
        (reg_no, owner, parking_fee())
        /        |          \
     Bike       Car        Truck
                 |
            ElectricCar

ParkingLot ──has many──> ParkingSlot ──holds──> Vehicle
     │
     └──creates──> Ticket ──links──> Vehicle + ParkingSlot
```

---

## 🔮 Ideas to Extend

- Save data to a JSON file or SQLite database
- Add a Tkinter or Streamlit GUI
- Monthly passes for regular users
- Different rates for night time or weekends
- Multi-floor parking

---

## 👨‍💻 Author

**Dharmesh Kumar**: Senior Tech Instructor, Quad AI School of Technology & Management, Bengaluru

- GitHub: [@Dharmeshkumar2327](https://github.com/Dharmeshkumar2327)
- LinkedIn: [Dharmesh Kumar](https://www.linkedin.com/in/dharmesh-kumar-293a89235)

If this project helped you, please give it a ⭐ on GitHub!

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
