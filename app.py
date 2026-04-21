from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Database configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Mit@12345',
    'database': 'railway'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search_trains():
    source = request.form['source']
    destination = request.form['destination']

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT train_id, train_name, seats_available FROM trains WHERE source = %s AND destination = %s"
    cursor.execute(query, (source, destination))
    trains = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('search.html', trains=trains, source=source, destination=destination)

@app.route('/payment/<int:train_id>')
def payment(train_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT train_name FROM trains WHERE train_id = %s"
    cursor.execute(query, (train_id,))
    train = cursor.fetchone()

    cursor.close()
    conn.close()

    if train:
        return render_template('payment.html', train=train, train_id=train_id)
    else:
        return "Train not found", 404

@app.route('/book', methods=['POST'])
def book_ticket():
    train_id = request.form['train_id']
    name = request.form['name']
    age = request.form['age']
    gender = request.form['gender']
    payment_method = request.form['payment_method']
    ticket_price = 200  # Fixed price as requested

    conn = get_db_connection()
    cursor = conn.cursor()

    # Insert passenger
    passenger_query = "INSERT INTO passengers (name, age, gender) VALUES (%s, %s, %s)"
    cursor.execute(passenger_query, (name, age, gender))
    passenger_id = cursor.lastrowid

    # Insert booking
    booking_query = "INSERT INTO bookings (passenger_id, train_id, ticket_price, payment_status, payment_method) VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(booking_query, (passenger_id, train_id, ticket_price, 'Paid', payment_method))

    # Reduce seats available
    update_query = "UPDATE trains SET seats_available = seats_available - 1 WHERE train_id = %s"
    cursor.execute(update_query, (train_id,))

    conn.commit()
    cursor.close()
    conn.close()

    return redirect(url_for('bookings'))

@app.route('/bookings')
def bookings():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT b.booking_id, p.name, t.train_name, b.payment_status
    FROM bookings b
    JOIN passengers p ON b.passenger_id = p.passenger_id
    JOIN trains t ON b.train_id = t.train_id
    """
    cursor.execute(query)
    bookings_data = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('bookings.html', bookings=bookings_data)

@app.route('/cancel/<int:booking_id>')
def cancel_booking(booking_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    # Get train_id before deleting booking
    select_query = "SELECT train_id FROM bookings WHERE booking_id = %s"
    cursor.execute(select_query, (booking_id,))
    result = cursor.fetchone()

    if result:
        train_id = result[0]

        # Delete booking
        delete_query = "DELETE FROM bookings WHERE booking_id = %s"
        cursor.execute(delete_query, (booking_id,))

        # Increase seats available
        update_query = "UPDATE trains SET seats_available = seats_available + 1 WHERE train_id = %s"
        cursor.execute(update_query, (train_id,))

        conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for('bookings'))

if __name__ == '__main__':
    app.run(debug=True)