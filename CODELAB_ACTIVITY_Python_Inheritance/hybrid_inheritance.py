# Hybrid Inheritance
class Person:
    def __init__(self, name):
        self.name = name

class Programmer(Person):
    def role(self):
        print(self.name, "is a programmer.")

class Project:
    def __init__(self, project_name):
        self.project_name = project_name

class TeamLead(Programmer, Project):
    def __init__(self, name, project_name):
        Programmer.__init__(self, name)
        Project.__init__(self, project_name)

    def details(self):
        print(self.name, "leads the project:", self.project_name)

lead = TeamLead("Daniel", "Bird Game 3")
lead.role()
lead.details()