name= list(input("please enter the name of the anime : ").split())
hello={name.upper() for name in name if len(name)>4}
print(hello)