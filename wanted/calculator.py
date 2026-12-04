def addition(a,b):
    sumation=a+b
    return sumation
def subtraction(a,b):
    subtraction=a-b
    return subtraction
def multiplication(a,b):
    multiplication=a*b
    return multiplication
def division(a,b):
   
    if b==0:
        print("we can't divide this using 0")
    return a/b
while True:
    print('smart calculator'.center(25, '*'))
    print("1 for addition")
    print('2 for subtraction')
    print('3 for multiplication')
    print('4 for division')
    print('5 for exit')
    a=int(input('enter your choice : '))
    if a==5:
        print('the calculator is closed')
        break
    num1=int(input('enter the first number : '))
    num2=int(input('enter the second number : '))
    if a==1:
        print("The Addition :",addition(num1,num2))
    elif a==2:
        print("The Subtraction : ", subtraction(num1,num2))
    elif a==3:
        print('The Multiplication : ', multiplication(num1,num2))
    elif a==4:
        print('The Division : ', division(num1,num2))
    else:
        print("the number is invalid")