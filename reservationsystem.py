class TrainBooking:
    def __init__(self, source, destination, available_seats, berth_types, time_slots):
        self.source = source
        self.destination = destination
        self.available_seats = available_seats
        self.berth_types = berth_types
        self.time_slots = time_slots

    def book_ticket(self, num_tickets, berth_choice, time_choice):
        try:
            if num_tickets <= 0:
                raise ValueError("Ticket quantity must be at least 1.")
            if num_tickets > self.available_seats:
                raise ValueError(f"Only {self.available_seats} seat(s) available.")

            if not (1 <= berth_choice <= len(self.berth_types)):
                raise ValueError("Invalid berth choice.")

            if not (1 <= time_choice <= len(self.time_slots)):
                raise ValueError("Invalid time choice.")

            # Update seat count
            self.available_seats -= num_tickets

            # Booking details
            total_cost = 1000 * num_tickets # ₹1000 per ticket
            print("\n" + "*" * 25)
            print(f"** TRAIN TICKET BOOKING **")
            print("*" * 25)
            print(f"Route: {self.source} ➝ {self.destination}")
            print(f"Berth Type: {self.berth_types[berth_choice - 1]}")
            print(f"Time Slot: {self.time_slots[time_choice - 1]}")
            print(f"Total Tickets: {num_tickets}")
            print(f"Total Cost: ₹{total_cost:,}")
            print("*" * 25)
            print(f"✅ Successfully booked {num_tickets} ticket(s).")
            print(f"🎟️ Remaining Seats: {self.available_seats}")
        except ValueError as e:
            print(f"❌ Error: {e}")


# Initialize booking system
train = TrainBooking(
    "Coimbatore", "Chennai", 100,
    ["Sleeper", "AC Chair", "AC Sleeper"],
    ["6:00 AM", "2:00 PM", "6:00 PM", "10:00 PM"]
)

# User input for booking
try:
    print("\nAvailable Berths:")
    for i, berth in enumerate(train.berth_types, 1):
        print(f"{i}. {berth}")

    berth_choice = int(input("\nChoose Berth (1-3): "))

    print("\nAvailable Time Slots:")
    for i, time in enumerate(train.time_slots, 1):
        print(f"{i}. {time}")

    time_choice = int(input("\nChoose Time Slot (1-4): "))
    num_tickets = int(input("\nEnter Number of Tickets: "))

    train.book_ticket(num_tickets, berth_choice, time_choice)

except ValueError:
    print("❌ Invalid input! Please enter a valid number.")
