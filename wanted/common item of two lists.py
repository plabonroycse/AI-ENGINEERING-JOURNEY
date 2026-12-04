n=list(map(int, input('enter the numbers that you want to make a list : ').split()))
b=list(map(int, input('enter the numbers that you want to make the second list : ').split()))
common=[]
for i in n:
    if i in b:
        if i not in common:
            common.append(i)
print(f'the common of the two lists is {common}')