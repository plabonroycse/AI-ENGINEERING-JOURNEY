n=list(map(int,input('enter the numbers to make the first list : ').split()))
m=list(map(int, input('enter the numbers to make the second list : ').split()))
uncommon=[]
for i in n:
    if i not in m:
        uncommon.append(i)
print(f'the uncommon of the first list is {uncommon}')