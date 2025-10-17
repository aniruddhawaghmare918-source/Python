class Bank:

    def getInfo(self):
        print(f"The Bank Name = {self.bank_name}")
        print(f"The Acc Balance = {self.acc_balance}")
        print("=================================")

    def diposite(self, amount):
        self.acc_balance = self.acc_balance + amount
        print("Your Amount has been Credited!")
        print("=================================")

    def withDraw(self, amount):
        if self.acc_balance > amount:
            self.acc_balance = self.acc_balance - amount
            print("Your Amount has been Debited!")
            print("=================================")
        else:
            print("Insufficient Balance")
            print("=================================")


b1 = Bank()
b1.bank_name = "Axis Bank"
b1.acc_balance = 100
b1.getInfo()

b1.diposite(500)
b1.getInfo()


b1.withDraw(250)
b1.getInfo()