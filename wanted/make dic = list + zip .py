name=list(input('enter the names to make a list : ').split())
age=list(map(int, input("enter the ages to make a list : ").split()))
details=dict(zip(name, age))
print(details)