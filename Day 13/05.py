class Railway:

    def __init__(self, railway_name, available_tickets) :
        self.railway_name = railway_name
        self.available_tickets = available_tickets
        print(f"Train is ready to go")
        print("\n")


    def getstatus(self):
        print(f"The Train Name : {self.railway_name}")
        print(f"Available Tickets :{self.available_tickets}")
        print("\n")


    def ticketBooking(self, ticket_book=1):
        if self.available_tickets > 0 :
         self.available_tickets = self.available_tickets - ticket_book 
         print("your Ticket has been booked")
         print("\n")

        else :
           print("Train is full")


    def ticketCanclation(self, ticket_cancel=1):
        if self.ticketBook > ticket_cancel:
            self.ticketBook = self.ticketBook + ticket_cancel
            print("Your Ticket has been Cancelled")
            print("\n")
        else :
            print("your Ticket has not been cancelled")


r1 = Railway("Rajdhani Express " , 5 )
r1.getstatus()


r1.ticketBooking()
r1.ticketBooking()
r1.ticketBooking()
r1.ticketBooking()
r1.ticketBooking()
r1.ticketBooking()

r1.getstatus()



r1.ticketCanclation()
r1.getstatus()