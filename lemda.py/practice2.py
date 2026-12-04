number=list(map(int, input("please enter the numbers to make a list : ").split()))
hello=list(filter(lambda x:x%2==0,number))
jack=list(map(lambda x:x**2,hello))
print(f"the real list is : {number}")
print(f"the filterd list is : {hello}")
print(f"the squared list is : {jack}")
with open("filehave.txt","w") as file:
    for n in jack:
        file.writelines(str(n)+"\n")