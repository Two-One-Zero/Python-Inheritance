# Multiple Inheritance
class Person:
    def __init__(self, name):
        self.name = name


class Allowance:
    def __init__(self, monthly_allowance):
        self.monthly_allowance = monthly_allowance


class Student(Person, Allowance):
    def __init__(self, name, monthly_allowance):
        super().__init__(name) # Super function
        Allowance.__init__(self, monthly_allowance)
   

    def details(self):
        print(self.name, "has a monthly allowance of", self.monthly_allowance, "pesos")

student = Student("Oscar", 6000)
student.details()