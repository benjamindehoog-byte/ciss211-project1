"""Project #1 calculation module. Complete the two functions; keep their names.
The functions work with valid inputs from the bounded app controls.
Do not import Streamlit into this file. Keep PROJECT_SPEC.md and test_planner.py unchanged.
"""
REFRESHMENT_PRICES = {"Basic": 2.00, "Standard": 3.50, "Premium": 5.00}
ROOM_FEES = {"Campus room": 0.00, "Community room": 40.00}


def calculate_event_cost(attendees, package, room):
    unit_price = REFRESHMENT_PRICES[package]
    subtotal = round(attendees * unit_price, 2)
    #this is the code recommended by Copilot, which works like an if statement, but is more compact. It checks if attendees is greater than or equal to 50, and if so, applies a 10% discount to the subtotal. Otherwise, it sets the discount to 0.00.Z
    discount = round(subtotal * 0.10, 2) if attendees >= 50 else 0.00
    #the room fee is calculated after the discount is applied, and is added to the total cost. The total cost is rounded to two decimal places.
    room_fee = ROOM_FEES[room]
    total = round(subtotal - discount + room_fee, 2)

    return {
        "subtotal": subtotal,
        "discount": discount,
        "room_fee": room_fee,
        "total": total,
    }


def budget_balance(budget, total):
    return round(budget - total, 2)


