try:
    name=input("Enter the name of the student : ")
    marks=int(input("Enter student marks : "))
    if marks<0 or marks>100:
        raise ValueError("Marks can not be negative and greater then 100")
    print('Marks saved')
except ValueError as e:
    print(e)
else:
    print(f'Name  : {name}')
    print(f"Marks : {marks}")
    if marks>=80:
        print(f"Grade : A+")
    elif marks>70:
        print(f"Grade : A")
    elif marks>=60:
        print(f"Grade : A-")
    elif marks >=50:
        print(f"Grade : B")
    elif marks>=40:
        print(f"Grade : C")
    elif marks>=33:
        print(f"Grade : D")
    else:
        print(f" Grade : F")
finally:
    print("=====Validation Finished=====")