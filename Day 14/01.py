class Company:

    def getCompanyName(self):
        print("The Company Name = Google")

class Programmer(Company):

    def getProgrammerInfo(self):
        print("Hey I am a Python Developer!")


p1 = Programmer()
p1.getProgrammerInfo()
p1.getCompanyName()