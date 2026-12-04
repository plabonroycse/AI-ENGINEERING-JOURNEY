n=int(input('enter a number : '))
total=0
while n>0:
    a=n%10
    total+=a
    n=n//10
print(f'the total of the digit of the numbers is {total}')