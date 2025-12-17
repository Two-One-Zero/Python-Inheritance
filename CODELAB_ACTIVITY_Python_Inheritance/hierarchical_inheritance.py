# Hierarchical Inheritance
class Person:
    def __init__(self, name):
        self.name = name

class Artist(Person):
    def role(self):
        print(self.name, "is an artist")

class Programmer(Person):
    def role(self):
        print(self.name, "is a programmer")

artist = Artist("Ocsar")
artist.role()

programmer = Programmer("Daniel")
programmer.role()