#[new_value for item in iterable if condition]

name=list(map(int,input("Enter the numbers to make a list : ").split()))
new=[i for i in name if i%2!=0]
print(new)