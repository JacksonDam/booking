from round1_booking.booking import BookingService


def test_happy_path_booking_and_lookup():
    service = BookingService(3)
    booking = service.book("alice", 1)
    assert service.get_booking(booking.booking_id) == booking
    assert service.available_seats() == [2, 3]


def test_cancel_releases_seat():
    service = BookingService(2)
    booking = service.book("alice", 1)
    assert service.cancel(booking.booking_id, "alice") is True
    assert service.available_seats() == [1, 2]
