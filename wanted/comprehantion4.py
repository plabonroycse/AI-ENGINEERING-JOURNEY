number=list(map(int, input("enter the marks of your friends to make a list : ").split()))
r=[i for i in number if i>0] 
print(r)