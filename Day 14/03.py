class Company:

    def getComapnyName(self):
        print("Company Name = Atos")


class Programer:
    def getProgramerName(self):
        print("Hello i am python Developer")



class Employeer(Company, Programer):
    def getEmployeerName(self):
        print("Hello i am child of Programer")


e1 = Employeer()
e1.getEmployeerName()
e1.getProgramerName()
e1.getComapnyName()



# class Father:

#     def getFatherName(self):
#         print("I am a Father")



# class Mother :
#     def getMotherName(self):
#         print("I am Mother")



# class Child(Father, Mother):
#     def getChildName(self):
#         print("I am child")




# c1 = Child()
# c1.getChildName()
# c1.getMotherName()
# c1.getFatherName()


