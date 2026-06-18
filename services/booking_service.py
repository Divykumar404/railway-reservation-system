from models.ticket import Ticket

class BookingService:

    def __init__(self):
        self.tickets = []


    def book_ticket(
        self,
        pnr,
        passenger,
        train,
        seat_number
    ):
        if not train.book_seat():

            print("\nNo seats available.")
            return None

        ticket = Ticket(
            pnr,
            passenger,
            train,
            seat_number
        )

        self.tickets.append(ticket)

        print("\nTicket booked successfully.")

        return ticket


    def show_all_tickets(self):
        if not self.tickets:

            print("\nNo tickets booked.")
            return

        print("\n===== BOOKED TICKETS =====")

        for ticket in self.tickets:

            ticket.display_ticket()


    def search_ticket(self, pnr):
        for ticket in self.tickets:

            if ticket.pnr == pnr:
                return ticket

        return None


    def get_total_tickets(self):
        return len(self.tickets)