class Company:

    def getComapnyName(self):
        print("Company Name = Atos")



class Programer(Company):
    def getProgramerName(self):
        print("Hello i am python Developer")



class Employeer(Company):
    def getEmployeerName(self):
        print("Hello i am child of Programer")


class Worker(Company):
    def getWorkerInfo(self):
        print("Hello I am a  Worker")


w1 = Worker()
w1.getWorkerInfo()
w1.getComapnyName()

        
e1 = Employeer()
e1.getEmployeerName()
e1.getComapnyName()


p1 = Programer()
p1.getProgramerName()
p1.getComapnyName()




# class Parent:

#     def getParentName(self):
#         print("I am a Parent")


# class ChildOne(Parent):

#     def getChildOneName(Self):
#         print("I am a child 1")


# class ChildTwo(Parent) :

#     def getChildTwoName(Self):
#         print("I am child 2")



# class ChildThree(Parent) :

#     def getChildThreeName(Self):
#         print("I am child 3")



# c1 = ChildThree()
# c1.getChildThreeName()
# c1.getParentName()



# c1 = ChildTwo()
# c1.getChildTwoName()
# c1.getParentName()

# c1 = ChildOne()
# c1.getChildOneName()
# c1.getParentName()


















