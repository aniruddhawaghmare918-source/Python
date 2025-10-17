class Bank :

    def getInfo(self) :
        print(f"Bank Name : {self.Bank_Name}")
        print(f"Acc Balance : {self.Acc_Balance}")
        print("======================================")

    def Deposite(self, amount) :
        self.Acc_Balance = self.Acc_Balance + amount
        print("your amount has been credited")
        print("=========================================")


    def Withdraw(self, amount) :
        if self.Acc_Balance > amount :
           self.Acc_Balance = self.Acc_Balance - amount
           print("Your account has been debited")
           print("========================================")
        else :
         print("Insufficient Balance")
         print("==============================================")

b1 = Bank()
b1.Bank_Name = "SBI"
b1.Acc_Balance = 1000
b1.getInfo()


b1.Deposite(400)
b1.getInfo()


b1.Withdraw(100)
b1.getInfo()