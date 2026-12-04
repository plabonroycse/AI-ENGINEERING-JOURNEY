n=input('enter a number : ')
total=0
for i in n:
    if int(i)%2!=0:
        total+=int(i)
print(f'the total of the digits of the number is {total}')