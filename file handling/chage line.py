with open("text.txt", "r") as file:
    new=[]
    for line in file:
        if line.strip()=="ankan":
            new.append("plabon roy\n")
        else:
            new.append(line)
with open("text.txt", "w") as f:
    f.writelines(new)