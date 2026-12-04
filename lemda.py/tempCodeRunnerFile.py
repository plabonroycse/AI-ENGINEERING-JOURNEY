for i in range(5):
    if i==2:
        for j in range(5):
            print("* ", end=" ")
    else:
        for i in range(5):
            print(" "*2,"* ",end=" ")
    print( )