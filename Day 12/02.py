class Bank :

    def getInfo(self):
        print(f"The Bank Name = {self.Bank_Name}")
        print(f"The Acc Balance = {self.Acc_Balance}")
        print("=======================================")


    def deposite(self, amount) :
        self.Acc_Balance = self.Acc_Balance + amount
        print("your account has been credited")
        print("===========================================")

    def withDraw(self, amount) :
       if self.Acc_Balance > amount :
          self.Acc_Balance = self.Acc_Balance - amount
          print("your account has been debited")
          print("==============================================")  
       else :  
    
        print("Insufficent Balance")
        print("===============================================")     


b1 = Bank()
b1.Bank_Name = "HDFC"
b1.Acc_Balance = 100
b1.getInfo()


b1.deposite (500)
b1.getInfo()


b1.withDraw(300)
b1.getInfo()

