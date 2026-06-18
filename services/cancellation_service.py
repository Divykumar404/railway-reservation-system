class CancellationService:

    def __init__(self, booking_service):
        self.booking_service = booking_service


    def cancel_ticket(self, pnr):
        ticket = (
            self.booking_service
            .search_ticket(pnr)
        )

        if ticket is None:

            print("\nTicket not found.")
            return False

        ticket.train.cancel_seat()

        self.booking_service.tickets.remove(
            ticket
        )

        print("\nTicket cancelled successfully.")

        return True