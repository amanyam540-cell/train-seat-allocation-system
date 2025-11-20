# TRAIN SEAT ALLOCATION SYSTEM 

train = {
    "Train No": 101,
    "Train Name": "Express Line",
    "Source": "Delhi",
    "Destination": "Kerala",
    "Total Seats": 20
}
# Seat type mapping for 20 seats
seat_type = {
    1:"Window", 2:"Middle", 3:"Upper",
    4:"Window", 5:"Middle", 6:"Upper",
    7:"Window", 8:"Middle", 9:"Upper",
    10:"Window", 11:"Middle", 12:"Upper",
    13:"Window", 14:"Middle", 15:"Upper",
    16:"Window", 17:"Middle", 18:"Upper",
    19:"Window", 20:"Middle"
}

# Seat status and booking details
seats = {i: "Available" for i in range(1, 21)}
bookings = {}   # seat_no : {name, age}


def show_train():
    print("\n--- TRAIN DETAILS ---")
    for k, v in train.items():
        print(f"{k}: {v}")


def view_seats():
    print("\n--- SEAT AVAILABILITY ---")
    for s in seats:
        print(f"Seat {s} ({seat_type[s]}): {seats[s]}")


def book_ticket():
    try:
        n = int(input("\nHow many tickets do you want to book? "))
    except:
        print("Invalid number.")
        return

    if n <= 0:
        print("Enter a valid number of tickets.")
        return

    available = [s for s in seats if seats[s] == "Available"]
    if n > len(available):
        print("Not enough seats available.")
        return

    # Show seats only AFTER ticket count
    print("\n--- SEAT AVAILABILITY ---")
    for s in seats:
        print(f"Seat {s} ({seat_type[s]}): {seats[s]}")

    selected = []
    info = []

    for i in range(n):
        # Ask for seat
        try:
            seat_no = int(input(f"\nEnter seat number for passenger {i+1}: "))
        except:
            print("Invalid seat number.")
            return

        # Seat validation
        if seat_no not in seats:
            print("Seat doesn't exist.")
            return
        elif seats[seat_no] == "Booked":
            print("That seat is already booked.")
            return
        elif seat_no in selected:
            print("You already selected that seat.")
            return

        # Passenger Name
        name = input("Enter passenger name: ")

        # Safe age input
        try:
            age = int(input("Enter passenger age: "))
        except:
            print("Invalid age.")
            return

        # Smart suggestions
        if age >= 60 and seat_type[seat_no] != "Window":
            print("Suggestion: Elder passengers prefer window seats.")
        if age <= 12 and seat_type[seat_no] != "Window":
            print("Suggestion: Children prefer window seats.")

        selected.append(seat_no)
        info.append({"name": name, "age": age})

    # Confirmation Screen
    print("\nPlease confirm your booking:")
    for i in range(n):
        print(f"Seat {selected[i]} ({seat_type[selected[i]]}) → {info[i]['name']} ({info[i]['age']} yrs)")

    # Final confirmation
    if input("Confirm? (y/n): ").lower() == "y":
        for i in range(n):
            seatno = selected[i]
            seats[seatno] = "Booked"
            bookings[seatno] = info[i]
        print("\n Booking Successful!")
    else:
        print("Booking Cancelled.")


def cancel_ticket():
    try:
        seat_no = int(input("Enter seat number to cancel: "))
    except:
        print("Invalid input.")
        return

    if seat_no in bookings:
        passenger = bookings.pop(seat_no)
        seats[seat_no] = "Available"
        print(f" Booking cancelled for {passenger['name']} (Seat {seat_no}).")
    else:
        print("No booking found.")


def view_bookings():
    print("\n--- CURRENT BOOKINGS ---")
    if not bookings:
        print("No bookings yet.")
    else:
        for s, details in bookings.items():
            print(f"Seat {s} ({seat_type[s]}): {details['name']} ({details['age']} yrs)")


# ===== MAIN MENU LOOP =====
while True:
    print("""
==== TRAIN SEAT ALLOCATION SYSTEM ====
1. View Train Details
2. View Seat Availability
3. Book Ticket(s)
4. Cancel Ticket
5. View All Bookings
6. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        show_train()
    elif choice == "2":
        view_seats()
    elif choice == "3":
        book_ticket()
    elif choice == "4":
        cancel_ticket()
    elif choice == "5":
        view_bookings()
    elif choice == "6":
        print(" Thank you for using the system!")
        break
    else:
        print("Invalid option.")