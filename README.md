# 🏨 Hotel Booking System

A modern and interactive **Hotel Booking System** built with **Python** and **Streamlit**. This application allows users to browse available hotels, securely book rooms using credit card authentication, generate downloadable PDF reservation tickets, and maintain booking records.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red?logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-blue?logo=pandas)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Features

- 🏨 Browse available hotels with images
- 📍 View hotel details including city and price
- ✅ Display only available hotels
- 📋 Select hotels using a dropdown menu
- 💳 Secure credit card validation
- 🔐 Password authentication for payment
- 📄 Download reservation ticket as a PDF
- 💾 Store booking details in `reservations.csv`
- 🎈 Modern and responsive Streamlit interface

---

## 📸 Screenshots

### Home Page

![alt text](homepage.png)

### Booking Page

![alt text](bookingpage.png)

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **Pandas**
- **ReportLab**
- **CSV** (for data storage)

---

## 📂 Project Structure

```
Hotel-Booking-System/
│
├── app.py
├── hotels.csv
├── cards.csv
├── cardsecurity.csv
├── reservations.csv
├── requirements.txt
├── README.md
│
├── images/
│   ├── hotel1.jpg
│   ├── hotel2.jpg
│   ├── hotel3.jpg
|
└── .gitignore
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/your-username/Hotel-Booking-System.git
```

### Navigate to the project

```bash
cd Hotel-Booking-System
```

### Create a virtual environment (Optional)

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install streamlit pandas reportlab
```

### Run the application

```bash
streamlit run app.py
```

The application will be available at

```
http://localhost:8501
```

---

## 📄 How It Works

1. Browse available hotels.
2. Select a hotel from the dropdown.
3. Enter customer information.
4. Enter credit card details.
5. Authenticate the payment.
6. Confirm the booking.
7. Download the reservation ticket as a PDF.
8. Booking details are stored in `reservations.csv`.

---

## 📁 CSV Files

### hotels.csv

Stores hotel information.

| Column | Description |
|---------|-------------|
| id | Hotel ID |
| name | Hotel Name |
| city | Hotel Location |
| price | Room Price |
| available | Availability |
| image | Hotel Image Path |

### cards.csv

Contains valid credit card details.

### cardsecurity.csv

Contains credit card passwords for authentication.

### reservations.csv

Stores confirmed bookings.

---

## 📦 Requirements

```
streamlit
pandas
reportlab
```

---

## 🌐 Deployment

This project can be deployed using **Streamlit Community Cloud**.

1. Push the project to GitHub.
2. Login to Streamlit Community Cloud.
3. Create a new app.
4. Select your repository.
5. Deploy.

**Live Demo**

```
https://hotelbookinglearning.streamlit.app/
```

## 🧪 Demo Card Details

To test the booking process, use the following demo payment details.

### Demo Card 1 (Valid)

| Field | Value |
|-------|-------|
| Card Number | `1234` |
| Expiration Date | `12/26` |
| Card Holder | `JOHN SMITH` |
| CVC | `123` |
| Card Password | `mypass` |

### Demo Card 2 (Payment Validation Only)

| Field | Value |
|-------|-------|
| Card Number | `5678` |
| Expiration Date | `12/28` |
| Card Holder | `JANE SMITH` |
| CVC | `456` |

> **Note:** Only Card 1 has a corresponding password in `cardsecurity.csv`. Card 2 can be used to test payment validation, but authentication will fail unless you add a matching password entry to `cardsecurity.csv`.

---

## 📝 Updating Demo Cards

### cards.csv

Add valid payment cards in the following format:

```csv
number,expiration,cvc,holder
1234,12/26,123,JOHN SMITH
5678,12/28,456,JANE SMITH
```

### cardsecurity.csv

Store the authentication password for each card:

```csv
number,password
1234,mypass
```

> **Important:** Every card number used in `cards.csv` that should successfully authenticate must also have a matching entry in `cardsecurity.csv`.

---

## 🚀 Future Improvements

- User authentication
- Admin dashboard
- SQLite / PostgreSQL database
- Email confirmation
- Payment gateway integration
- Booking cancellation
- Hotel search and filters
- Ratings & Reviews
- Booking history
- Dark mode
- Multi-language support

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a new branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Added new feature"
```

4. Push to GitHub.

```bash
git push origin feature-name
```

5. Open a Pull Request.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Ashwin V**

- GitHub: https://github.com/Ashwin16052002
- LinkedIn: https://www.linkedin.com/in/ashwin-v-5124992a9/

---