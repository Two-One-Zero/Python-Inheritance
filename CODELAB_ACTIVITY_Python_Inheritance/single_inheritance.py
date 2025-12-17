# Single Inheritance
class Person:
    def __init__(self, name):
        self.name = name
       
class Student(Person):

    def __init__(self, name, student_id):
        super().__init__(name)   # Super function
        self.student_id = student_id

    def introduce(self):
        print(self.name, "is a student", "and his student ID is", self.student_id)

    

student = Student("Oscar", "241-0306-1")
student.introduce()

