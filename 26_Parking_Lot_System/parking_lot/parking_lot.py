"""
parking_lot.py
--------------
The ParkingLot class: manages slots, tickets and revenue.

Author: Dharmesh Kumar
"""

import csv

from .slot import ParkingSlot
from .ticket import Ticket


class ParkingLot:
    """Manages all slots, active tickets and the history of closed tickets."""

    SIZE_PREFIX = {"small": "S", "medium": "M", "large": "L"}

    def __init__(self, name, small=0, medium=0, large=0):
        self.name = name
        self.slots = []
        self.active = {}        # reg_no -> Ticket (vehicles currently inside)
        self.history = []       # closed tickets

        for size, count in (("small", small), ("medium", medium), ("large", large)):
            prefix = ParkingLot.SIZE_PREFIX[size]
            for i in range(1, count + 1):
                self.slots.append(ParkingSlot(f"{prefix}-{i:02d}", size))

    # ------------------------------------------------------------------
    # Class method: ready-made parking lot layouts
    # ------------------------------------------------------------------
    @classmethod
    def create(cls, name, total_slots):
        """
        Build a lot from a total number of slots:
        40% small (bikes), 50% medium (cars), 10% large (trucks).
        """
        if total_slots < 3:
            raise ValueError("Need at least 3 slots")
        large = max(1, total_slots * 10 // 100)
        small = total_slots * 40 // 100
        medium = total_slots - small - large
        return cls(name, small=small, medium=medium, large=large)

    # ------------------------------------------------------------------
    # Main operations
    # ------------------------------------------------------------------
    def find_free_slot(self, vehicle):
        for slot in self.slots:
            if slot.can_fit(vehicle):
                return slot
        return None

    def park(self, vehicle, entry_time=None):
        """Park a vehicle and return its ticket."""
        if vehicle in self:
            raise ValueError(f"{vehicle.reg_no} is already parked")
        slot = self.find_free_slot(vehicle)
        if slot is None:
            raise RuntimeError(f"Sorry, no free {vehicle.size} slot for {vehicle.reg_no}")
        slot.park(vehicle)
        ticket = Ticket(vehicle, slot, entry_time)
        self.active[vehicle.reg_no] = ticket
        return ticket

    def unpark(self, reg_no, exit_time=None):
        """Remove a vehicle, close its ticket and return the ticket."""
        reg_no = reg_no.replace(" ", "").replace("-", "").upper()
        ticket = self.active.pop(reg_no, None)
        if ticket is None:
            raise KeyError(f"{reg_no} is not parked here")
        ticket.close(exit_time)
        ticket.slot.free()
        self.history.append(ticket)
        return ticket

    def find(self, reg_no):
        """Return the active ticket of a vehicle, or None."""
        return self.active.get(reg_no.replace(" ", "").replace("-", "").upper())

    # ------------------------------------------------------------------
    # Reports
    # ------------------------------------------------------------------
    @property
    def revenue(self):
        return sum(t.fee for t in self.history)

    def free_count(self, size=None):
        return sum(1 for s in self.slots if s.is_free and (size is None or s.size == size))

    def status(self):
        lines = [f"\n{self.name} - {len(self)} parked / {len(self.slots)} slots"]
        for size in ("small", "medium", "large"):
            slots = [s for s in self.slots if s.size == size]
            if slots:
                lines.append(f"  {size.title():<7}: {self.free_count(size)} free of {len(slots)}")
                lines.append("    " + "  ".join(str(s) for s in slots))
        lines.append(f"  Revenue so far: Rs {self.revenue}")
        return "\n".join(lines)

    def top_payers(self, n=3):
        """Highest fees first - uses Ticket.__lt__ for sorting."""
        return sorted(self.history, reverse=True)[:n]

    def export_history(self, path):
        """Save all closed tickets to a CSV file (open it in Excel)."""
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["ticket_no", "reg_no", "type", "owner", "slot",
                             "entry_time", "exit_time", "fee"])
            for t in self.history:
                writer.writerow([t.ticket_no, t.vehicle.reg_no, t.vehicle.__class__.__name__,
                                 t.vehicle.owner, t.slot.slot_id,
                                 f"{t.entry_time:%Y-%m-%d %H:%M}",
                                 f"{t.exit_time:%Y-%m-%d %H:%M}", t.fee])
        return len(self.history)

    # ------------------------------------------------------------------
    # Operator overloading
    # ------------------------------------------------------------------
    def __len__(self):
        """len(lot) -> number of vehicles currently parked."""
        return len(self.active)

    def __contains__(self, vehicle):
        """`car in lot` -> True if that vehicle is parked."""
        return vehicle.reg_no in self.active

    def __str__(self):
        return f"{self.name} ({len(self)}/{len(self.slots)} occupied)"
