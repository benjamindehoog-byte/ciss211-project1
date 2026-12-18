"""CIS 211 Project #1: AI-assisted portfolio. Supplied navigation starter.
Run with: python -m streamlit run app.py
Keep the three navigation entries and the two function interfaces in planner.py.
"""
import streamlit as st
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="Learning Portfolio", layout="centered")


def home_page():
    st.title("Benjamin D. — Learning Portfolio")

    st.subheader("Introduction")
    st.write("""My purpose is to develop proficiency in programming
    software for financial applications. My personal motivation is
    to become proficient in commonly used financial software and
    to understand the underlying programming logic. This portfolio
    is intended for students and those interested in business
    technology. It showcases my coursework in Python and Streamlit,
    including an interactive event planner that demonstrates how
    programming can transform user inputs into meaningful financial
    information through cost estimates, budget calculations and
    data visualization.""")


    st.subheader("Programming skills")
    skills = [
        "Python programming",
        "Streamlit app development",
        "Loops and control flow",
        "Data handling with Python",
    ]
    for skill in skills:
        st.markdown(f"- {skill}")

    st.subheader("Profile")
    profile = {
        "Academic interests": "Financial Economics, financial software, and business technology",
        "Current learning focus": "Python programming and financial data analysis",
        "Portfolio purpose": "Exploring practical applications of programming in finance and business",
    }
    for label, value in profile.items():
        st.write(f"**{label}:** {value}")

def coursework_page():
    st.title("Coursework Showcase")

    st.subheader("Lab 4")
    st.write(
        "In Lab 4, I developed and published a Streamlit application using Python lists, dictionaries, loops, and control flow. The lab focused on organizing and presenting information through a web application. I learned how to store structured information in Python and use loops to display it systematically. This lab helped me understand the relationship between data organization and its presentation to users."
    )

    st.subheader("Lab 5")
    st.write(
        "In Lab 5, I built upon the skills acquired in Lab 4 by developing an interactive order calculator for a fictional bakery. The application used Streamlit widgets and Python functions to process customer orders, calculate discounts and delivery fees, and display order totals. I learned the importance of input validation, accurate calculations, and testing business rules at specific thresholds. This lab helped me understand how programming can be used to automate financial calculations and support business operations."
    )

def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption("Fictional estimate only. No bookings, payments, or records are saved by this app.")
    with st.expander("How your estimate is calculated"):
        refreshment_prices = ", ".join(
            f"{name}: ${price:.2f} per attendee"
            for name, price in REFRESHMENT_PRICES.items()
        )
        room_fees = ", ".join(
            f"{name}: ${fee:.2f} fixed fee"
            for name, fee in ROOM_FEES.items()
        )

        st.markdown(
            f"""
            - **Refreshments:** {refreshment_prices}. The subtotal is the
              selected price multiplied by the number of attendees.
            - **Discount:** A 10% discount is applied to the refreshment
              subtotal when attendance is 50 or more; otherwise, there is no
              discount.
            - **Room:** {room_fees}. The selected fee is charged once and is
              not discounted or multiplied by attendance.
            - **Total:** The discounted refreshment cost plus the room fee.
            - **Remaining budget:** Your budget minus the total. The status is
              **Within budget** when the remaining amount is zero or more;
              otherwise, it is **Over budget**.
            """
        )

    # Keep widget values inside the calculator's specified bounds.
    left, right = st.columns(2)
    with left:
        attendees = st.number_input(
            "Attendees",
            min_value=1,
            max_value=200,
            value=20,
            step=1,
        )
        package = st.selectbox("Refreshment package", list(REFRESHMENT_PRICES.keys()))

    with right:
        room = st.selectbox("Room", list(ROOM_FEES.keys()))
        budget = st.number_input(
            "Budget ($)",
            min_value=0.00,
            max_value=2000.00,
            value=100.00,
            step=0.01,
            format="%.2f",
        )

    show_chart = st.checkbox("Show cost chart", value=True)

    costs = calculate_event_cost(attendees, package, room)
    #this allows us to calculate the remaining budget and determine if we are within budget or over budget based on the total cost of the event.
    remaining = budget_balance(budget, costs["total"])
    status = "Within budget" if remaining >= 0 else "Over budget"

    st.subheader("Cost quote")
    amount_columns = st.columns(4)
    amount_columns[0].metric("Subtotal", f"${costs['subtotal']:.2f}")
    amount_columns[1].metric("Discount", f"${costs['discount']:.2f}")
    amount_columns[2].metric("Room fee", f"${costs['room_fee']:.2f}")
    amount_columns[3].metric("Total", f"${costs['total']:.2f}")

    st.write(f"**Remaining budget:** ${remaining:.2f}")
    st.write(f"**Budget status:** {status}")

    # The refreshments component is shown after discount; the room fee stays fixed.
    refreshments_after_discount = round(
        costs["subtotal"] - costs["discount"], 2
    )
    st.subheader("Cost components")
    st.table({
        "Component": ["Refreshments after discount", "Room fee"],
        "Amount": [
            f"${refreshments_after_discount:.2f}",
            f"${costs['room_fee']:.2f}",
        ],
    })

    # The chart is optional and does not control the quote or table.
    if show_chart:
        st.subheader("Cost chart")
        st.bar_chart(
            {
                "Component": ["Refreshments after discount", "Room fee"],
                "Cost": [refreshments_after_discount, costs["room_fee"]],
            },
            x="Component",
            y="Cost",
            horizontal=True,
        )

# Supplied navigation: these three callbacks are the app's three pages.
# You may change page content, but do not replace this with another framework.
nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
