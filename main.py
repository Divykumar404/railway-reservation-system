from models.train import Train
from models.passenger import Passenger

from services.train_service import TrainService
from services.booking_service import BookingService
from services.cancellation_service import CancellationService

from utils.generators import (
    generate_pnr,
    generate_passenger_id
)

from utils.validators import (
    validate_name,
    validate_age,
    validate_phone,
    validate_gender
)


train_service = TrainService()

booking_service = BookingService()

cancellation_service = (
    CancellationService(
        booking_service
    )
)


train_service.add_train(
    Train(
        101,
        "Rajdhani Express",
        "Ahmedabad",
        "Mumbai",
        100,
        500
    )
)

train_service.add_train(
    Train(
        102,
        "Shatabdi Express",
        "Surat",
        "Delhi",
        80,
        700
    )
)

train_service.add_train(
    Train(
        103,
        "Duronto Express",
        "Mumbai",
        "Kolkata",
        120,
        900
    )
)


while True:

    print("\n")
    print("=" * 50)
    print("RAILWAY RESERVATION SYSTEM")
    print("=" * 50)

    print("1. View Trains")
    print("2. Search Train")
    print("3. Book Ticket")
    print("4. View Tickets")
    print("5. Cancel Ticket")
    print("6. Exit")

    choice = input(
        "\nEnter Your Choice: "
    )

    if choice == "1":

        train_service.show_all_trains()

    elif choice == "2":

        train_id = int(
            input(
                "Enter Train ID: "
            )
        )

        train = (
            train_service
            .search_train_by_id(
                train_id
            )
        )

        if train:

            train.display_info()

        else:

            print(
                "\nTrain not found."
            )

    elif choice == "3":

        train_id = int(
            input(
                "Enter Train ID: "
            )
        )

        train = (
            train_service
            .search_train_by_id(
                train_id
            )
        )

        if train is None:

            print(
                "\nTrain not found."
            )

            continue

        name = input(
            "Enter Name: "
        )

        if not validate_name(name):

            print(
                "Invalid Name."
            )

            continue

        age = int(
            input(
                "Enter Age: "
            )
        )

        if not validate_age(age):

            print(
                "Invalid Age."
            )

            continue

        gender = input(
            "Enter Gender: "
        )

        if not validate_gender(
            gender
        ):

            print(
                "Invalid Gender."
            )

            continue

        phone = input(
            "Enter Phone Number: "
        )

        if not validate_phone(
            phone
        ):

            print(
                "Invalid Phone Number."
            )

            continue

        passenger = Passenger(
            generate_passenger_id(),
            name,
            age,
            gender,
            phone
        )

        seat_number = (
            train.total_seats
            -
            train.available_seats
            +
            1
        )

        ticket = (
            booking_service
            .book_ticket(
                generate_pnr(),
                passenger,
                train,
                seat_number
            )
        )

        if ticket:
            print(
                "\nBooking Successful."
            )

            ticket.display_ticket()

    elif choice == "4":
        booking_service.show_all_tickets()


    elif choice == "5":
        pnr = input(
            "Enter PNR: "
        )

        cancellation_service.cancel_ticket(
            pnr
        )

    elif choice == "6":
        print(
            "\nThank You."
        )

        break

    else:
        print(
            "\nInvalid Choice."
        )