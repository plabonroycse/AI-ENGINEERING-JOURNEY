student = {
    "name": "Ankan",
    "age": 20,
    "marks": 85
}

print(student)
for key, value in student.items():
    print(key, ":", value)

students = {
    "Ankan": 85,
    "Rahim": 90,
    "Karim": 75
}

top = ""

max_marks = -1

for name, marks in students.items():
    if marks > max_marks:
        max_marks = marks
        top = name

print("Top student:", top, max_marks)