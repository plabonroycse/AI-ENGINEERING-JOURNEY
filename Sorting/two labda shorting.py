students = [
    ["Rahim", 80, 20],
    ["Karim", 80, 18],
    ["Siam", 70, 22],
    ["Jamil", 80, 18]
]

students.sort(key=lambda x: (x[1], x[2]))

print(students)




#[['Siam', 70, 22],
 #['Karim', 80, 18],
 #['Jamil', 80, 18],
 #['Rahim', 80, 20]]