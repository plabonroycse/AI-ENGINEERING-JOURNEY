students = [
    ["Rahim", 80, 20],
    ["Karim", 80, 18],
    ["Siam", 70, 22],
    ["Jamil", 90, 19]
]

students.sort(key=lambda x: x[1])

print(students)


#output

#[['Siam', 70, 22],
#['Rahim', 80, 20],
#['Karim', 80, 18],
#['Jamil', 90, 19]]