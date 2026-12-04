print("========== STUDENT MANAGEMENT SYSTEM ==========")

students = {}

while True:

    print("""
1. Add Student
2. Show All Students
3. Search Student
4. Update Student
5. Remove Student
6. Search by Department
7. Highest CGPA
8. Lowest CGPA
9. Average CGPA
10. Exit
""")

    choice = int(input("Enter your choice: "))


    # =========================
    # 1. ADD STUDENT
    # =========================

    if choice == 1:

        student_id = input("Enter student ID: ")

        name = input("Enter student name: ")

        age = int(input("Enter student age: "))

        department = input("Enter department: ")

        semester = int(input("Enter semester: "))

        cgpa = float(input("Enter CGPA: "))

        students[student_id] = {
            "name": name,
            "age": age,
            "department": department,
            "semester": semester,
            "cgpa": cgpa
        }

        print("Student added successfully!")


    # =========================
    # 2. SHOW ALL STUDENTS
    # =========================

    elif choice == 2:

        if not students:
            print("No student available.")

        else:

            for student_id, information in students.items():

                print("\nStudent ID:", student_id)

                for key, value in information.items():
                    print(key, ":", value)


    # =========================
    # 3. SEARCH STUDENT
    # =========================

    elif choice == 3:

        student_id = input("Enter student ID: ")

        if student_id in students:

            print("\nStudent Information:")

            for key, value in students[student_id].items():
                print(key, ":", value)

        else:
            print("Student not found.")


    # =========================
    # 4. UPDATE STUDENT
    # =========================

    elif choice == 4:

        student_id = input("Enter student ID: ")

        if student_id in students:

            print("""
1. Name
2. Age
3. Department
4. Semester
5. CGPA
""")

            option = int(input("What do you want to update? "))


            if option == 1:
                students[student_id]["name"] = input("Enter new name: ")


            elif option == 2:
                students[student_id]["age"] = int(
                    input("Enter new age: ")
                )


            elif option == 3:
                students[student_id]["department"] = input(
                    "Enter new department: "
                )


            elif option == 4:
                students[student_id]["semester"] = int(
                    input("Enter new semester: ")
                )


            elif option == 5:
                students[student_id]["cgpa"] = float(
                    input("Enter new CGPA: ")
                )


            else:
                print("Invalid option.")

            print("Update completed.")

        else:
            print("Student not found.")


    # =========================
    # 5. REMOVE STUDENT
    # =========================

    elif choice == 5:

        student_id = input("Enter student ID: ")

        if student_id in students:

            students.pop(student_id)

            print("Student removed successfully.")

        else:
            print("Student not found.")


    # =========================
    # 6. SEARCH BY DEPARTMENT
    # =========================

    elif choice == 6:

        department = input("Enter department: ")

        found = False

        for student_id, information in students.items():

            if information["department"] == department:

                print("\nStudent ID:", student_id)

                for key, value in information.items():
                    print(key, ":", value)

                found = True

        if not found:
            print("No student found in this department.")


    # =========================
    # 7. HIGHEST CGPA
    # =========================

    elif choice == 7:

        if not students:

            print("No student available.")

        else:

            highest_id = None
            highest_cgpa = -1

            for student_id, information in students.items():

                if information["cgpa"] > highest_cgpa:

                    highest_cgpa = information["cgpa"]
                    highest_id = student_id

            print("\nHighest CGPA:")
            print("Student ID:", highest_id)
            print("Name:", students[highest_id]["name"])
            print("CGPA:", highest_cgpa)


    # =========================
    # 8. LOWEST CGPA
    # =========================

    elif choice == 8:

        if not students:

            print("No student available.")

        else:

            lowest_id = None
            lowest_cgpa = float("inf")

            for student_id, information in students.items():

                if information["cgpa"] < lowest_cgpa:

                    lowest_cgpa = information["cgpa"]
                    lowest_id = student_id

            print("\nLowest CGPA:")
            print("Student ID:", lowest_id)
            print("Name:", students[lowest_id]["name"])
            print("CGPA:", lowest_cgpa)


    # =========================
    # 9. AVERAGE CGPA
    # =========================

    elif choice == 9:

        if not students:

            print("No student available.")

        else:

            total = 0

            for information in students.values():

                total += information["cgpa"]

            average = total / len(students)

            print("Average CGPA:", average)


    # =========================
    # 10. EXIT
    # =========================

    elif choice == 10:

        print("Program terminated.")

        break


    else:

        print("Invalid choice.")