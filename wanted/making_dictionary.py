name=list(input("please enter the names of your friends : ").split())
marks=list(map(int, input("please enter the marks of your friends : ").split()))
dictionary=dict(zip(name, marks))
print(dictionary)