class Company :

    def getCompanyName(self) :
        print("Company Name is Atos")


class Programer(Company) :

    def getProgramerName(self):
        print("I am Python Programer")


class Officer(Company):
    def getOfficerName(self):
        print("I am a Officer")


class Worker(Officer, Programer):
    def getWorkerName(self):
        print("I am a Worker")


w1 = Worker()
w1.getWorkerName()
w1.getOfficerName()
w1.getProgramerName()
w1.getCompanyName()