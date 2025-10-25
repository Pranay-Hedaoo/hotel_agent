import streamlit as st
from dotenv import load_dotenv, set_key
import requests
from datetime import date
import os

load_dotenv()

st.set_page_config(page_title="🏨 Hotel Booking Agent", layout="centered")
st.title("🏨 Hotel Booking Agent")

# -------------------- User Input --------------------
city = st.text_input("City", value=os.getenv("CITY", ""))
checkin_str = os.getenv("CHECKIN")
checkout_str = os.getenv("CHECKOUT")

checkin = st.date_input(
    "Check-in Date",
    min_value=date.today(),
    value=date.fromisoformat(checkin_str) if checkin_str else date.today()
)

checkout = st.date_input(
    "Check-out Date",
    min_value=date.today(),
    value=date.fromisoformat(checkout_str) if checkout_str else date.today()
)

adults = st.number_input("Adults", 1, 10, int(os.getenv("ADULTS", 1)))
children = st.number_input("Children", 0, 5, int(os.getenv("CHILDREN", 0)))
rooms = st.number_input("Rooms", 1, 5, int(os.getenv("ROOMS", 1)))

# -------------------- Button --------------------
if st.button("Search Hotels"):
    # Save inputs to .env
    set_key(".env", "CITY", city)
    set_key(".env", "CHECKIN", str(checkin))
    set_key(".env", "CHECKOUT", str(checkout))
    set_key(".env", "ADULTS", str(adults))
    set_key(".env", "CHILDREN", str(children))
    set_key(".env", "ROOMS", str(rooms))

    try:
        response = requests.post(
            "http://127.0.0.1:8000/search_hotels",
            json={
                "city": city,
                "checkin": str(checkin),
                "checkout": str(checkout),
                "adults": adults,
                "children": children,
                "rooms": rooms
            }
        )
        data = response.json()
        if data["status"] == "success":
            st.success(data["message"])
        else:
            st.error(data["message"])
    except Exception as e:
        st.error(f"Error: {e}")
