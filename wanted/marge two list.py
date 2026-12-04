n=list(map(int, input('enter the numbers that you want to make a list : ').split()))
b=list(map(int, input('enter the numbers that you want to make the second list : ').split()))
marged=n+b
marged.sort()
a=list(set(marged))
print(a)