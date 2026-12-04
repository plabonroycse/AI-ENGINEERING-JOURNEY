class Student:
    def __init__(self,name, roll):
        self.name=name
        self.roll=roll
info=[]
for i in range(2):
    s=Student(input("name:"), int(input("roll: ")))
    info.append(s)
name1=int(input("enter the search roll : "))
found=False
for s in info:
    if s.roll==name1:
        print(s.name)
        found=True
        break
    else:
        print("sorry we have not got any  name according to the roll number")