details={}
while True:
    print("----------STUDENT INFORMATION-----------")
    print('1 Add student')
    print('2 view student')
    print('3 search student')
    print('4 update cgpa')
    print('5 delete student')
    print('6 exit')
    choice=int(input('please enter your choice : '))

    if choice==1:
        print("please enter the details below.")

        name=input('enter the name of the student : ')
        age=int(input('the age of the student : '))
        cgpa=float(input('enter the cgpa : '))
        details[name]={
        'age': age,
        'cgpa':cgpa
    }
    elif choice==2:
        print('showing the information.....')
        print()
        for key, value in details.items():
            print(f'Name : {key}')
            print(f"Age  : {value['age']}")
            print(f"cgpa : {value['cgpa']}")
            print()
    elif choice==3:
        print('search quary....')
        print()
        nam=input("Enter the name of the student to find out the student : ")
        if nam in details:
            print("searching started")
            print("the student is in the data base")
            print(f'name : {nam}')
            print(f'age  : {details[nam]["age"]}')
            print(f'cgpa : {details[nam]["cgpa"]}')
        else:
            print('student not found')
        print()
    elif choice==4:
        print('we are going to update the cgpa')
        print()
        n=input('enter the name of the student to change the cgpa : ')
        if n in details:
            new_cgpa=float(input("Enter the cgpa : "))
            details[n]['cgpa']=new_cgpa
            print("cgpa changed successfully.")
        else:
            print('invalid input')
        print()
    elif choice==5:
        print('deletation of the student data.....')
        nn=input("Enter the name of the student : ")
        if nn in details:
            del details[nn]
            print("deleted data successfully......")
        else:
            print("Invalid input")
        print()
    elif choice==6:
        print('we are exiting..........')
        break