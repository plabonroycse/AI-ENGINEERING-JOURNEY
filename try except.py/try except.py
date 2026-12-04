while True:
    print("--------Calculator--------")
    print("1 add")
    print("2 subtract")
    print("3 multiply")
    print("4 divide")
    print("5 exit")
    try:
        choice=int(input("Enter your choice : "))
        if choice==1:
            a=int(input("enter the first number : "))
            b=int(input("Enter the second number : "))
            sum=a+b
            print(f'The summation is : {sum}')
        if choice==2:
            a=int(input("Enter the first number : "))
            b=int(input("Enter the second number : "))
            sub=a-b
            print(f'The subtraction is : {sub}')
        if choice==3:
            a=int(input("enter  the first number : "))
            b=int(input("enter the second number : "))
            mul=a*b
            print(f' The multiplication is : {mul}')
        if choice==4:
            a=int(input('Enter the first number : '))
            b=int(input("Enter the second number : "))
            if b!=0:
                div=a/b
                print(f'The division is : {div:.3f}')
        if choice==5:
            print("We are exiting the programe.....")
            break
    except ValueError:
        print("Please enter the valid numbers......")
