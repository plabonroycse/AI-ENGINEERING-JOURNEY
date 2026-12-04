class Person:
    def __init__(self, name):
        self.name=name
class Student(Person):
    def __init__(self, name, student_id):
        super().__init__(name)
        self.student_id=student_id
    def show_details(self):
        print(f"the name of the student is {self.name} and the student id is {self.student_id}")
s=Student(input("please enter the name of the student : "), int(input("please enter the id number : ")))
s.show_details()