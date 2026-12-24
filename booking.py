
from models import TableBooking

bookings = []


def make_booking(name, phone, date, time, guests):

    try:
        booking = TableBooking(
            customer_name=name,
            phone=phone,
            guests=int(guests),
            date=date,
            time=time
        )

        bookings.append(booking)

        return f"""
🎉 TABLE BOOKING CONFIRMED!

Booking ID: {len(bookings)}
Name: {booking.customer_name}
Phone: {booking.phone}
Date: {booking.date}
Time: {booking.time}
Guests: {booking.guests}

Thank you for choosing Crystal Restaurant!
"""

    except Exception as error:
        return f"Booking Error: {error}"


def get_bookings():
    return bookings
