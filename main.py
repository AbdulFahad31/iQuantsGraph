print("===WELCOME TO BOOKMYSHOW===")

print("===SIGN UP===")

uname = input("enter you uname:")
pwd = input("enter pwd:")

print("===LOGIN===")

username = input("Enter username: ")
password = input("Enter password: ")

if username == uname and password == pwd:
    print("Login Successful!")
else:
    print("Invalid Username or Password")
    exit()

movie = input("enter the movie name:")

theatre = input("which theatre:")

day = int(input("enter which day:"))
if day == 1:
    price = 200
else:
    price = 150
total_seats = 100
booked_seats = 0

upcoming_movies = {"Arasan","AOT","Scene","Indian3","and many other movies coming"}

while True:
    print("\n1.View Movie")

    print("\n2.Book Ticket")
    
    print("\n3.Cancel Tickets")

    print("\n4.Check available seats")

    print("\n5.upcoming movies")

    print("\n6.rating")

    print("\n7.exit")

    choice = int(input("Enter your choice:"))

    if choice == 1:
        print("movie:",movie)
        print("ticket price:",price)

    elif choice == 2:

        name = input("Enter your name: ")
        seats = int(input("Enter the no of seats:"))

        if seats<1:
            print("Invalid no of seats: ")

        elif seats> total_seats - booked_seats:
            print("no seats available ")

        elif seats> 6:
            print("you can book only upto 6 seats not more than that")

        else:

            booked_seats = booked_seats + seats
            amount = seats * price

            print("Booking succesfull")
            print("Customer name:",name)
            print("Tickets:",seats)
            print("Total amount:",amount)

    elif choice == 3:

        seats = int(input("enter the no of tickets to cancel"))

        if seats <= 0 or seats > booked_seats:

            print("Invalid cancellation")
        else:

            booked_seats = booked_seats - seats
            print("Tickets cancelled successfully")


    elif choice == 4:

        available = total_seats - booked_seats
        print("available seats:",available)

    elif choice == 5:

        print(upcoming_movies)

    elif choice == 6:
        
        rating = int(input("Enter your rating for the movie"))
        print(rating)

    elif choice == 7:

        print("thank you")
        print("come and book tickets next time")
        exit()

    else: 

        print("invalid choice")
