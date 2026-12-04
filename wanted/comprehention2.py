name=list(input("please enter the names of your friends : ").split())
name1=[i.upper() if len(i)>4 else "short name" for i in name]
print(name1)