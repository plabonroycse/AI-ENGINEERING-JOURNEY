n=int(input('enter the number that you want to know the largest digit of the number  : '))
largest=0
while n>0:
    s=n%10
    if s>largest:
        largest=s
    n=n//10
print(f'the largest digit of the number is {largest}')