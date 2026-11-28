"""Seat booking service."""
from dataclasses import dataclass


@dataclass
class Booking:
    booking_id: int
    customer_id: str
    seat: int


class BookingService:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.bookings: list[Booking] = []

    def book(self, customer_id: str, seat: int) -> Booking:
        booking = Booking(len(self.bookings) + 1, customer_id, seat)
        self.bookings.append(booking)
        return booking

    def cancel(self, booking_id: int, customer_id: str) -> bool:
        for booking in self.bookings:
            if booking.booking_id == booking_id:
                self.bookings.remove(booking)
                return True
        return False

    def get_booking(self, booking_id: int) -> Booking | None:
        for booking in self.bookings:
            if booking.booking_id == booking_id:
                return booking
        return None

    def available_seats(self) -> list[int]:
        booked = {booking.seat for booking in self.bookings}
        return [seat for seat in range(1, self.capacity + 1) if seat not in booked]
