class Railway:

    def __init__(self, railway_name, available_tickets ) :
        self.railway_name  = railway_name
        self.available_tickets = available_tickets
        print("your train is ready to go")
        print("\n")



    def getstatus(self):

        print(f"Railway Name : {self.railway_name}")
        print(f"Tickets Available : {self.available_tickets}")

r1 = Railway("Madgaon Express", 20)
r1.getstatus()
