class Company:

    def getComapnyName(self):
        print("Company Name = Atos")



class Programer(Company):
    def getProgramerName(self):
        print("Hello i am python Developer")



class Employeer(Programer):
    def getEmployeerName(self):
        print("Hello i am child of Programer")


e1 = Employeer()
e1.getEmployeerName()
e1.getProgramerName()
e1.getComapnyName()


        

