import sqlite3

con = sqlite3.connect("cinema.db")
cur = con.cursor()
cur.execute("PRAGMA foreign_keys = ON")


# 1. CREATE TABLES

def create_tables():

    cur.execute("""
    CREATE TABLE IF NOT EXISTS shows (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        movie_name TEXT NOT NULL,
        show_date TEXT NOT NULL,
        show_time TEXT NOT NULL,
        total_seats INTEGER NOT NULL CHECK(total_seats > 0),
        price REAL NOT NULL CHECK(price >= 0)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        show_id INTEGER NOT NULL,
        customer_name TEXT NOT NULL,
        seats_booked INTEGER NOT NULL CHECK(seats_booked >= 1),
        FOREIGN KEY(show_id) REFERENCES shows(id)
    )
    """)

    con.commit()


# 2. ADD SHOW

def add_show(movie_name, show_date, show_time, total_seats, price):

    cur.execute("""
    INSERT INTO shows(movie_name, show_date, show_time, total_seats, price)
    VALUES (?, ?, ?, ?, ?)
    """, (movie_name, show_date, show_time, total_seats, price))

    con.commit()
    print("Show added! Show ID:", cur.lastrowid)


# 3. AVAILABLE SEATS

def available_seats(show_id):

    cur.execute("SELECT total_seats FROM shows WHERE id=?", (show_id,))
    result = cur.fetchone()

    if result is None:
        return None

    total = result[0]

    cur.execute("""
    SELECT COALESCE(SUM(seats_booked), 0)
    FROM bookings WHERE show_id=?
    """, (show_id,))

    booked = cur.fetchone()[0]

    return total - booked


# 4. BOOK TICKETS

def book_tickets(show_id, customer_name, seats):

    cur.execute("""
    SELECT movie_name, price FROM shows WHERE id=?
    """, (show_id,))

    show = cur.fetchone()

    if show is None:
        print("No show found with ID", show_id)
        return

    movie, price = show

    if seats < 1:
        print("Seats must be at least 1.")
        return

    available = available_seats(show_id)

    if available == 0:
        print("Sorry,", movie, "is housefull.")
        return

    if seats > available:
        print("Only", available, "seats available for", movie)
        return

    # Extra feature: Maximum 6 tickets

    if seats > 6:
        print("You can book only up to 6 tickets.")
        return

    cur.execute("""
    INSERT INTO bookings(show_id, customer_name, seats_booked)
    VALUES (?, ?, ?)
    """, (show_id, customer_name, seats))

    con.commit()

    print("Booking successful!")
    print("Booking ID:", cur.lastrowid)
    print("Customer:", customer_name)
    print("Movie:", movie)
    print("Seats:", seats)
    print("Amount: Rs.", seats * price)


# 5. CANCEL BOOKING

def cancel_booking(booking_id):

    cur.execute("""
    SELECT seats_booked FROM bookings WHERE id=?
    """, (booking_id,))

    result = cur.fetchone()

    if result is None:
        print("No booking found with ID", booking_id)
        return

    cur.execute("DELETE FROM bookings WHERE id=?", (booking_id,))
    con.commit()

    print("Booking cancelled!")
    print("Seats released:", result[0])


# 6. VIEW BOOKINGS

def view_bookings(show_id):

    cur.execute("""
    SELECT b.customer_name, b.seats_booked,
           b.seats_booked * s.price
    FROM bookings b
    JOIN shows s ON b.show_id = s.id
    WHERE b.show_id=?
    """, (show_id,))

    result = cur.fetchall()

    if not result:
        print("No bookings found.")
        return

    for row in result:
        print("Customer:", row[0],
              "| Seats:", row[1],
              "| Amount: Rs.", row[2])


# 7. REVENUE REPORT

def revenue_report():

    cur.execute("""
    SELECT s.movie_name,
           COALESCE(SUM(b.seats_booked), 0),
           COALESCE(SUM(b.seats_booked * s.price), 0)
    FROM shows s
    LEFT JOIN bookings b ON s.id = b.show_id
    GROUP BY s.id, s.movie_name
    ORDER BY COALESCE(SUM(b.seats_booked * s.price), 0) DESC
    """)

    result = cur.fetchall()
    grand_total = 0

    for row in result:
        print(row[0], "| Seats:", row[1], "| Revenue: Rs.", row[2])
        grand_total += row[2]

    print("Grand Total: Rs.", grand_total)


# EXTRA FEATURE 1: LIST ALL SHOWS

def list_shows():

    cur.execute("SELECT * FROM shows")
    result = cur.fetchall()

    if not result:
        print("No shows available.")
        return

    for row in result:
        print("ID:", row[0], "| Movie:", row[1],
              "| Date:", row[2], "| Time:", row[3],
              "| Seats:", row[4], "| Price:", row[5])


# MAIN MENU

def main():

    create_tables()

    while True:

        print("\n===== MOVIE TICKET BOOKING =====")
        print("1. Add Show")
        print("2. Book Tickets")
        print("3. Cancel Booking")
        print("4. Check Available Seats")
        print("5. View Bookings")
        print("6. Revenue Report")
        print("7. List All Shows")
        print("8. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                movie = input("Movie name: ")
                date = input("Date (YYYY-MM-DD): ")
                time = input("Time (HH:MM): ")
                seats = int(input("Total seats: "))
                price = float(input("Ticket price: "))

                if not movie.strip() or not date.strip() or not time.strip():
                    print("Please enter all show details.")
                elif seats <= 0 or price < 0:
                    print("Invalid seats or price.")
                else:
                    add_show(movie, date, time, seats, price)

            elif choice == 2:
                show_id = int(input("Show ID: "))
                name = input("Customer name: ")
                seats = int(input("Number of tickets: "))
                book_tickets(show_id, name, seats)

            elif choice == 3:
                booking_id = int(input("Booking ID: "))
                cancel_booking(booking_id)

            elif choice == 4:
                show_id = int(input("Show ID: "))
                available = available_seats(show_id)

                if available is None:
                    print("No show found.")
                else:
                    print("Available seats:", available)

            elif choice == 5:
                show_id = int(input("Show ID: "))
                view_bookings(show_id)

            elif choice == 6:
                revenue_report()

            elif choice == 7:
                list_shows()

            elif choice == 8:
                print("Thank you!")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Please enter valid input.")


if __name__ == "__main__":
    try:
        main()
    finally:
        con.close()
