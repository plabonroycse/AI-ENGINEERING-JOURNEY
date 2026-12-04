class Employe:
    def __init__(self, name, salary,pin1):
        self.name=name
        self.__salary=salary
        self.pin1=pin1
    def show_salary(self):
        attempt=0
        while attempt<3:
            pin=int(input("enter your pin : "))
            if self.pin1==pin:
                print(f"{self.name} your salary is {self.__salary}")
                break
            else:
                attempt+=1
                print("your entered pin is wrong")
        if attempt==3:
            print("your account is locked")
s=Employe(input("enter your name : "), int(input("enter your salary : ")), int(input("enter your pin : ")))
s.show_salary()