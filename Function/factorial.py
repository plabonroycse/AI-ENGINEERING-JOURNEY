def factorial(n):
    fact=1
    if n<=1:
        print('the number you have entered is not a positive number : ')
    else:
        for i in range(1, n+1):
            fact*=i
    return fact
r=factorial(int(input('enter a number that you want to make the factorial of the number : ')))
print(f'the factorial of the number is {r}')