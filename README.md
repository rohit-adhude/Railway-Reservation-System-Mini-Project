# Railway Reservation System

A beginner-friendly web application for railway ticket booking built with Python Flask and MySQL.

## Features

- Search trains by source and destination
- Book tickets with passenger details
- Payment simulation (UPI/Card)
- View and cancel bookings
- Clean, responsive UI

## Prerequisites

- Python 3.8 or higher
- MySQL Server
- Existing MySQL database named `railway` with the following tables:
  - `trains` (train_id, train_name, source, destination, seats_available)
  - `passengers` (passenger_id, name, age, gender)
  - `bookings` (booking_id, passenger_id, train_id, ticket_price, payment_status, payment_method)

## Installation

1. Clone or download this project
2. Navigate to the project directory
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Database Configuration

1. Make sure MySQL server is running
2. Update the database password in `app.py`:
   ```python
   db_config = {
       'host': 'localhost',
       'user': 'root',
       'password': 'your_actual_mysql_password',  # Replace with your password
       'database': 'railway'
   }
   ```

## Running the Application

1. Start the Flask development server:
   ```
   python app.py
   ```

2. Open your browser and go to `http://localhost:5000`

## Project Structure

```
railway-reservation/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── index.html        # Home page
│   ├── search.html       # Train search results
│   ├── payment.html      # Booking form
│   └── bookings.html     # Bookings list
└── static/               # Static files
    └── style.css         # CSS styles
```

## Routes

- `/` - Home page (search form)
- `/search` - Search trains (POST)
- `/payment/<train_id>` - Payment page
- `/book` - Process booking (POST)
- `/bookings` - View all bookings
- `/cancel/<booking_id>` - Cancel booking

## Notes

- Ticket price is fixed at ₹200
- Payment is simulated (no real payment processing)
- Seats are automatically managed (reduced on booking, increased on cancellation)
- Uses existing MySQL tables (no table creation/modification)