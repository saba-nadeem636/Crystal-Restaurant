
from langchain.tools import tool
from src.menu import load_menu
from src.database import get_connection
from datetime import datetime


# 1. Search food menu
@tool
def search_menu(food_name: str) -> str:
    """Search for a food item and its price."""

    menu = load_menu()

    for category, items in menu["categories"].items():
        for item in items:
            if food_name.lower() in item["name"].lower():
                return (
                    f"{item['name']} is available in {category}. "
                    f"Price: Rs. {item['price']}"
                )

    return f"Sorry, {food_name} is not available."


# 2. Get menu category
@tool
def get_menu_category(category: str) -> str:
    """Show all food items in a category."""

    menu = load_menu()

    for name, items in menu["categories"].items():
        if category.lower() == name.lower():
            return "\n".join(
                f"{item['name']} - Rs. {item['price']}"
                for item in items
            )

    return "Category not found."


# 3. Place food order
@tool
def place_order(
    customer_name: str,
    food_name: str,
    quantity: int
) -> str:
    """Save a confirmed food order."""

    if quantity <= 0:
        return "Quantity must be greater than zero."

    menu = load_menu()
    selected_item = None

    for category, items in menu["categories"].items():
        for item in items:
            if food_name.lower() == item["name"].lower():
                selected_item = item
                break
        if selected_item:
            break

    if not selected_item:
        return "Food item not available."

    price = selected_item["price"]
    total = price * quantity

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """INSERT INTO orders
            (customer_name, total_amount)
            VALUES (?, ?)""",
            (customer_name, total)
        )

        order_id = cursor.lastrowid

        cursor.execute(
            """INSERT INTO order_items
            (order_id, food_name, quantity, price)
            VALUES (?, ?, ?, ?)""",
            (order_id, selected_item["name"], quantity, price)
        )

        connection.commit()

        return (
            f"Order successfully placed! "
            f"Order ID: {order_id}. "
            f"Food: {selected_item['name']}. "
            f"Quantity: {quantity}. "
            f"Total: Rs. {total}."
        )

    except Exception as error:
        connection.rollback()
        return f"Order could not be saved: {error}"

    finally:
        connection.close()


# 4. Book a table
@tool
def book_table(
    customer_name: str,
    phone: str,
    booking_date: str,
    booking_time: str,
    guests: int
) -> str:
    """Save a confirmed table reservation.
    Date: YYYY-MM-DD. Time: HH:MM.
    Call only after customer confirmation.
    """

    if len(customer_name.strip()) < 2:
        return "Please provide a valid customer name."

    if len(phone.strip()) < 10 or len(phone.strip()) > 15:
        return "Please provide a valid phone number (10-15 characters)."

    if guests <= 0 or guests > 20:
        return "Guests must be between 1 and 20."

    try:
        booking_datetime = datetime.strptime(
            f"{booking_date} {booking_time}",
            "%Y-%m-%d %H:%M"
        )

        if booking_datetime <= datetime.now():
            return "Please select a future date and time."

    except ValueError:
        return "Invalid date or time format."

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """INSERT INTO reservations
            (customer_name, phone, booking_date, booking_time, guests)
            VALUES (?, ?, ?, ?, ?)""",
            (
                customer_name,
                phone,
                booking_date,
                booking_time,
                guests
            )
        )

        reservation_id = cursor.lastrowid
        connection.commit()

        return (
            f"🎉 TABLE BOOKED SUCCESSFULLY!\n"
            f"Booking ID: {reservation_id}\n"
            f"Name: {customer_name}\n"
            f"Phone: {phone}\n"
            f"Date: {booking_date}\n"
            f"Time: {booking_time}\n"
            f"Guests: {guests}"
        )

    except Exception as error:
        connection.rollback()
        return f"Booking could not be saved: {error}"

    finally:
        connection.close()


# 5. Check order history
@tool
def check_orders(customer_name: str) -> str:
    """Check food orders by customer name."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """SELECT order_id, total_amount, status
            FROM orders WHERE customer_name = ?""",
            (customer_name,)
        )

        orders = cursor.fetchall()

        if not orders:
            return "No orders found."

        return "\n".join(
            f"Order ID: {o[0]}, Total: Rs. {o[1]}, Status: {o[2]}"
            for o in orders
        )

    finally:
        connection.close()


# All restaurant tools
restaurant_tools = [
    search_menu,
    get_menu_category,
    place_order,
    book_table,
    check_orders
]
