import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title=" MSRTC Bus Booking", layout="wide")


buses = [
    {"Bus No": "MH12", "From": "Pune", "To": "Mumbai", "Time": "08:00", "Seats": 40},
    {"Bus No": "MH02", "From": "Mumbai", "To": "Nashik", "Time": "10:30", "Seats": 35},
    {"Bus No": "MH13", "From": "Pune", "To": "Nashik", "Time": "12:00", "Seats": 30},
]
        

if 'bookings' not in st.session_state:
    st.session_state.bookings = []

st.title(" MSRTC Bus Booking System")


tab1, tab2, tab3 = st.tabs([" Search Bus", "🎟 Book Ticket", " Booking Summary"])

# TAB 1: Search Buses
with tab1:
    st.header(" Search Available Buses")
    col1, col2 = st.columns(2)
    with col1:
        origin = st.selectbox("From", sorted(set(b["From"] for b in buses)))
    with col2:
        destination = st.selectbox("To", sorted(set(b["To"] for b in buses)))
    
    matched = [b for b in buses if b["From"] == origin and b["To"] == destination]
    
    if matched:
        st.success(f"{len(matched)} bus(es) found.")
        st.dataframe(pd.DataFrame(matched))
    else:
        st.warning("No buses found.")

# TAB 2: Book Ticket
with tab2:
    st.header("🎟 Book Your Ticket")

    selected_bus = st.selectbox("Choose a Bus", [b["Bus No"] for b in buses])
    passenger = st.text_input("Your Name")
    seat_number = st.number_input("Seat No.", min_value=1, max_value=50)
    book_date = st.date_input("Travel Date")

    if st.button("Book Now"):
        if passenger:
            st.session_state.bookings.append({
                "Name": passenger,
                "Bus No": selected_bus,
                "Seat": seat_number,
                "Date": book_date.strftime("%Y-%m-%d"),
                "Booked At": datetime.now().strftime("%Y-%m-%d %H:%M")
            })
            st.success("✅ Booking Successful!")
        else:
            st.error("Please enter your name.")

# TAB 3: Booking Summary
with tab3:
    st.header("📊 Your Bookings")
    if st.session_state.bookings:
        df = pd.DataFrame(st.session_state.bookings)
        st.dataframe(df)

        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("📥 Download Bookings CSV", csv, "bookings.csv", "text/csv")
    else:
        st.info("No bookings yet.")