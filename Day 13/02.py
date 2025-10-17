class Railway:

    def __init__(self, railway_name, avaiable_tickets):
        self.railway_name = railway_name
        self.avaiable_tickets = avaiable_tickets
        print("Railway is Ready to runing...")
        print("\n")

    
    def getStatus(self):
        print(f"The Train Name = {self.railway_name}")
        print(f"The Avaiable Seats = {self.avaiable_tickets}")
        print("\n")


    def ticketBooking( self, ticket_book=1):

        if self.avaiable_tickets > 0:
            self.avaiable_tickets = self.avaiable_tickets - ticket_book
            print("Your Ticket Has Been Booked!")
            print("\n")
        else:
            print("Train is Full! Kindly Check Tatkal!")

    def ticketCanclation():
        pass


r1 = Railway("Rajdhani Express", 5)
r1.getStatus()

r1.ticketBooking()
r1.ticketBooking()
r1.ticketBooking()
r1.ticketBooking()
r1.ticketBooking()
r1.ticketBooking()

r1.getStatus()