import streamlit as st
import app


# -------------------------
# STREAMLIT UI
# -------------------------

st.set_page_config(
    page_title="Hotel Booking",
    page_icon="🏨",
    layout="wide"
)

st.title("🏨 Hotel Booking System")

st.markdown("---")

# -------------------------
# SHOW AVAILABLE HOTELS
# -------------------------

available_hotels = app.df_hotels[
    app.df_hotels["available"] == "yes"
]

st.header("Available Hotels")

cols = st.columns(3)

for idx, (_, hotel) in enumerate(available_hotels.iterrows()):

    with cols[idx % 3]:

        st.image(hotel["image"], use_container_width=True)

        st.subheader(hotel["name"])

        st.write(f"📍 {hotel['city']}")

        st.write(f"💰 ₹{hotel['price']}")

        st.success("Available")

# -------------------------
# BOOKING SECTION
# -------------------------

st.markdown("---")

st.header("Book Hotel")

hotel_options = {
    f"{row['name']} - ₹{row['price']}":
    row["id"]
    for _, row in available_hotels.iterrows()
}

selected_hotel = st.selectbox(
    "Choose Hotel",
    hotel_options.keys()
)

hotel_id = hotel_options[selected_hotel]

customer_name = st.text_input("Customer Name")

st.subheader("Payment Details")

card_number = st.text_input("Card Number")

col1, col2 = st.columns(2)

with col1:
    expiration = st.text_input("Expiry Date")

with col2:
    cvc = st.text_input(
        "CVC",
        type="password"
    )

holder = st.text_input("Card Holder Name")

password = st.text_input(
    "Card Password",
    type="password"
)

# -------------------------
# BOOK BUTTON
# -------------------------

if st.button("Confirm Booking"):

    hotel = app.Hotel(hotel_id)

    credit_card = app.SecureCreditCard(card_number)

    if not hotel.available():
        st.error("Hotel not available.")

    elif not credit_card.validate(
        expiration,
        holder,
        cvc
    ):
        st.error("Payment validation failed.")

    elif not credit_card.authenticate(password):
        st.error("Authentication failed.")

    else:

        # BOOK HOTEL
        hotel.book()

        # SAVE RESERVATION
        reservation = app.pd.DataFrame([
            {
                "customer_name": customer_name,
                "hotel_id": hotel_id,
                "hotel_name": hotel.name,
                "date": app.datetime.now()
            }
        ])

        reservation.to_csv(
            "reservations.csv",
            mode="a",
            header=False,
            index=False
        )

        st.success("Booking Successful!")

        pdf = app.generate_pdf(
            customer_name,
            hotel.name
        )

        st.download_button(
            label="📄 Download Reservation Ticket",
            data=pdf,
            file_name="reservation_ticket.pdf",
            mime="application/pdf"
        )

        st.balloons()