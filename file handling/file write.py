name=input("Enter your name : ")
with open("text.txt", "w") as file:
    file.write(name)