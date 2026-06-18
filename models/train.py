class Train:

    def __init__(
        self,
        train_id,
        train_name,
        source,
        destination,
        total_seats,
        fare
    ):

        self.train_id = train_id
        self.train_name = train_name
        self.source = source
        self.destination = destination

        self.total_seats = total_seats
        self.available_seats = total_seats

        self.fare = fare

    def display_info(self):

        print("\nTrain Information")
        print("-" * 30)

        print(f"Train ID        : {self.train_id}")
        print(f"Train Name      : {self.train_name}")
        print(f"Source          : {self.source}")
        print(f"Destination     : {self.destination}")
        print(f"Total Seats     : {self.total_seats}")
        print(f"Available Seats : {self.available_seats}")
        print(f"Fare            : ₹{self.fare}")

    def book_seat(self):

        if self.available_seats > 0:

            self.available_seats -= 1
            return True

        return False

    def cancel_seat(self):

        if self.available_seats < self.total_seats:

            self.available_seats += 1
            return True

        return False