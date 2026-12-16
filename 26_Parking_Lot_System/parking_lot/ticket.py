"""
ticket.py
---------
Parking ticket given at entry and closed at exit.

Author: Dharmesh Kumar
"""

from datetime import datetime


class Ticket:
    """A ticket links a vehicle to a slot and records entry/exit time."""

    _next_number = 1            # class variable used to number tickets

    def __init__(self, vehicle, slot, entry_time=None):
        self.ticket_no = f"T{Ticket._next_number:04d}"
        Ticket._next_number += 1

        self.vehicle = vehicle
        self.slot = slot
        self.entry_time = entry_time or datetime.now()
        self.exit_time = None
        self.fee = 0

    @staticmethod
    def hours_between(start, end):
        """Return the time between two datetimes in hours."""
        return (end - start).total_seconds() / 3600

    def close(self, exit_time=None):
        """Close the ticket and calculate the fee (uses the vehicle's own parking_fee)."""
        self.exit_time = exit_time or datetime.now()
        if self.exit_time < self.entry_time:
            raise ValueError("Exit time cannot be before entry time")
        hours = Ticket.hours_between(self.entry_time, self.exit_time)
        self.fee = self.vehicle.parking_fee(hours)     # polymorphism!
        return self.fee

    @property
    def is_closed(self):
        return self.exit_time is not None

    def receipt(self):
        """Return a printable receipt."""
        hours = Ticket.hours_between(self.entry_time, self.exit_time or datetime.now())
        lines = [
            "=" * 40,
            "        QUAD PARKING - RECEIPT",
            "=" * 40,
            f"Ticket No : {self.ticket_no}",
            f"Vehicle   : {self.vehicle.__class__.__name__} {self.vehicle.reg_no}",
            f"Owner     : {self.vehicle.owner}",
            f"Slot      : {self.slot.slot_id}",
            f"Entry     : {self.entry_time:%d-%m-%Y %H:%M}",
            f"Exit      : {self.exit_time:%d-%m-%Y %H:%M}" if self.exit_time else "Exit      : --",
            f"Duration  : {hours:.2f} hr",
            f"Amount    : Rs {self.fee}",
            "=" * 40,
        ]
        return "\n".join(lines)

    # Operator overloading: lets us sort tickets by fee -> sorted(tickets)
    def __lt__(self, other):
        return self.fee < other.fee

    def __str__(self):
        state = f"Rs {self.fee}" if self.is_closed else "ACTIVE"
        return f"{self.ticket_no} | {self.vehicle.reg_no:<11} | slot {self.slot.slot_id} | {state}"
