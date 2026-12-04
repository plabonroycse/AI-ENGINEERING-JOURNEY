
while True:
    print("--------INFORMATION--------")
    print("1 add students")
    print("2 view students")
    print("3 search students")
    print("4 update cgpa")
    print("5 delete student")
    print("6 exit the program")
    print()
    choice=int(input("Enter your choice : "))
    if choice==1:
        print("We are adding students.......")
        print()
        name=input("Enter the name of the student: ")
        age=int(input("Enter the age : "))
        cgpa=float(input("Enter the cgpa : "))
        with open("text.txt", "a") as file:
            file.write(f'{name},{age},{cgpa}\n')
            print('added successfully')
    elif choice==2:
        with open("text.txt", "r") as f:
            for line in f:
                print(line.strip())
    elif choice==3:
        print("searching.....")
        name=input("Enter name of the student : ")
        with open("text.txt", "r") as f:
            found= False
            for line in f:
                data =line.strip().split(",")
                if data[0]== name:
                    found = True
                    print('found it')
                    print('Name : ',data[0])
                    print('Age  :', data[1])
                    print('CGPA :', data[2])
            if not found:
                print("not found")
    elif choice==4:
        print("Update the cgpa.....")
        name=input("Enter the name : ")
        new=float(input("Enter the cgpa : "))
        new_data=[]
        with open("text.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")
                if data[0]==name:
                    data[2]=str(new)
                new_data.append(",".join(data) + "\n")
        with open("text.txt", "w") as f:
            f.writelines(new_data)
            print("Updated successfully....")
    elif choice==5:
        print("deleting the student.......")
        name_to_delete = input("Enter name to delete: ")
        new_data = []
        with open("text.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")
                if data[0] != name_to_delete:
                    new_data.append(line)
        with open("text.txt", "w") as f:
            f.writelines(new_data)

        print("Deleted successfully!")
    elif choice==6:
        print("We are exiting the program.....")
        break
    