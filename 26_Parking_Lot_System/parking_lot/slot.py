"""
slot.py
-------
A single parking slot.

Author: Dharmesh Kumar
"""


class ParkingSlot:
    """One slot in the parking lot. It can hold one vehicle of the matching size."""

    def __init__(self, slot_id, size):
        self.slot_id = slot_id      # e.g. "M-03"
        self.size = size            # "small", "medium" or "large"
        self.vehicle = None         # None means the slot is free

    @property
    def is_free(self):
        return self.vehicle is None

    def can_fit(self, vehicle):
        return self.is_free and self.size == vehicle.size

    def park(self, vehicle):
        if not self.can_fit(vehicle):
            raise ValueError(f"Slot {self.slot_id} cannot take {vehicle.reg_no}")
        self.vehicle = vehicle

    def free(self):
        vehicle = self.vehicle
        self.vehicle = None
        return vehicle

    def __str__(self):
        status = self.vehicle.reg_no if self.vehicle else "FREE"
        return f"[{self.slot_id}] {status}"
