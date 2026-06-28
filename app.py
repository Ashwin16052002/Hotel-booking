import pandas as pd
from datetime import datetime
from io import BytesIO

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# -------------------------
# LOAD DATA
# -------------------------

df_hotels = pd.read_csv("hotels.csv", dtype={"id": str})
df_cards = pd.read_csv("cards.csv", dtype=str).to_dict(orient="records")
df_card_security = pd.read_csv("cardsecurity.csv", dtype=str)

# -------------------------
# CLASSES
# -------------------------

class Hotel:

    def __init__(self, hotel_id):
        self.hotel_id = hotel_id

        row = df_hotels[df_hotels["id"] == hotel_id]

        self.name = row["name"].squeeze()

    def available(self):

        availability = df_hotels.loc[
            df_hotels["id"] == self.hotel_id,
            "available"
        ].squeeze()

        return availability == "yes"

    def book(self):

        global df_hotels

        df_hotels.loc[
            df_hotels["id"] == self.hotel_id,
            "available"
        ] = "no"

        df_hotels.to_csv("hotels.csv", index=False)


class CreditCard:

    def __init__(self, number):
        self.number = number

    def validate(self, expiration, holder, cvc):

        card_data = {
            "number": self.number,
            "expiration": expiration,
            "holder": holder,
            "cvc": cvc
        }

        return card_data in df_cards


class SecureCreditCard(CreditCard):

    def authenticate(self, password):

        actual_password = df_card_security.loc[
            df_card_security["number"] == self.number,
            "password"
        ].squeeze()

        return password == actual_password


# -------------------------
# PDF GENERATOR
# -------------------------

def generate_pdf(customer_name, hotel_name):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer, pagesize=letter)

    styles = getSampleStyleSheet()

    content = [
        Paragraph("Hotel Reservation Ticket", styles["Title"]),
        Spacer(1, 20),
        Paragraph(f"Customer: {customer_name}", styles["Normal"]),
        Paragraph(f"Hotel: {hotel_name}", styles["Normal"]),
        Paragraph(
            f"Date: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
            styles["Normal"]
        ),
    ]

    doc.build(content)

    pdf = buffer.getvalue()
    buffer.close()

    return pdf