class Company:

    def getComapnyName(self):
        print("Company Name = Atos")



class Programer(Company):
    def getProgramerName(self):
        print("Hello i am python Developer")



class Employeer(Company):
    def getEmployeerName(self):
        print("Hello i am child of Programer")


class Worker(Employeer, Programer):
    def getWorkerInfo(self):
        print("Hello I am a  Worker")



w1 = Worker()
w1.getWorkerInfo()
w1.getEmployeerName()
w1.getProgramerName()
w1.getComapnyName()