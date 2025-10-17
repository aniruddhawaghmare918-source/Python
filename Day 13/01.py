# constructor


class Person:

    def __init__(self, name, domain, subnet):
        self.name = name
        self.domain = domain
        self.subnet = subnet
        print("Done!")

    def getInfo(self):
        print(f"The Name = {self.name}")
        print(f"The domain = {self.domain}")
        print(f"The subnet = {self.subnet}")


p1 = Person("Tejas", "Data kuch to", "Teaching")
p1.getInfo()