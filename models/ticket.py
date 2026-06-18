from datetime import datetime


class Ticket:

    def __init__(
        self,
        pnr,
        passenger,
        train,
        seat_number
    ):

        self.pnr = pnr

        self.passenger = passenger
        self.train = train

        self.seat_number = seat_number

        self.booking_date = datetime.now()

    def display_ticket(self):

        print("\nTicket Details")
        print("-" * 40)

        print(f"PNR          : {self.pnr}")

        print(
            f"Passenger    : "
            f"{self.passenger.name}"
        )

        print(
            f"Train        : "
            f"{self.train.train_name}"
        )

        print(
            f"Seat Number  : "
            f"{self.seat_number}"
        )

        print(
            f"Date         : "
            f"{self.booking_date.strftime('%d-%m-%Y %H:%M')}"
        )