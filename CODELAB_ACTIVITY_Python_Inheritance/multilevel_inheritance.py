# Multilevel Inheritance
class Person:
    def __init__(self, name):
        self.name = name

class Talent(Person):
    def show_role(self):
        print(self.name, "have a talent.")

class Artist(Talent):
    def expertise(self, field):
        print(self.name, "is an", field)

artist = Artist("Oscar")
artist.show_role()
artist.expertise("artist")