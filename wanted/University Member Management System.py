class member:
    def __init__(self, name, id):
        self.name=name
        self.id=id
    def show_info(self):
        print(f"your name is {self.name} and your id is {self.id}")
class student(member):
    def __init__(self, name, id, department):
        super().__init__(name, id)
        self.department=department
    def study(self):
        print(f"your name is {self.name} and your id is {self.id} and your department is {self.department}")
ob=student(input("please enter your name : "), int(input("please enter your id : ")), input("please enter your department : "))
ob.show_info()
ob.study()