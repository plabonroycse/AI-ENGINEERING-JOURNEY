n=input('enter a number : ')
ev=2
for i in n:
    if int(i)%2==0:
        if int(i)>ev:
            ev=int(i)
print(f'the largest even digit is {ev}')