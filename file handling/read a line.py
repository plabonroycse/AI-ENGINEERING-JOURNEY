n=int(input("Enter a number : "))
with open("text.txt", "r") as file:
    for i,line in enumerate(file):
        if i==n:
            print(line)