class TrainService:

    def __init__(self):
        self.trains = []

    def add_train(self, train):
        self.trains.append(train)


    def show_all_trains(self):
        if not self.trains:
            print("\nNo trains available.")
            return

        print("\n===== AVAILABLE TRAINS =====")

        for train in self.trains:
            train.display_info()


    def search_train_by_id(self, train_id):
        for train in self.trains:

            if train.train_id == train_id:
                return train

        return None


    def search_train_by_name(self, train_name):
        for train in self.trains:

            if train.train_name.lower() == train_name.lower():
                return train

        return None


    def search_train_by_route(self, source, destination):
        matching_trains = []

        for train in self.trains:

            if (
                train.source.lower() == source.lower()
                and
                train.destination.lower() == destination.lower()
            ):

                matching_trains.append(train)

        return matching_trains


    def check_seat_availability(self, train_id):
        train = self.search_train_by_id(train_id)

        if train:
            return train.available_seats

        return None