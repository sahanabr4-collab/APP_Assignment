class MovieTicket:
    def __init__(self, movie_name, theatre, seat_number):
        self.movie_name = movie_name
        self.theatre = theatre
        self.seat_number = seat_number
    def display(self):
        print(f"Movie: {self.movie_name} | Theatre: {self.theatre} | Seat: {self.seat_number}")

if __name__ == "__main__":
    ticket1 = MovieTicket("Interstellar", "PVR", "A10")
    ticket2 = MovieTicket("Inception", "INOX", "B12")
    ticket3 = MovieTicket("The Dark Knight", "Cinepolis", "C08")
    for ticket in (ticket1, ticket2, ticket3): ticket.display()
