student={
    "name":"plabon roy",
    "age":20,
    "university":"HSTU"
}
student["cgpa"]=3.91
student['age']=21
print(student)
for i in student:
    print(i)
for i in student.items():
    print(i)
for key, value in student.items():
    print(key, value)