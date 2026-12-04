n=list(map(int,input('enter the numbers to make the first list : ').split()))
m=list(map(int, input('enter the numbers to make the second list : ').split()))
k=list(set(n)^set(m))
print(f'the symmetric difference of the two list is {k}')