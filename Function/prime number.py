def function(n):
    for i in n:
        if i<=1:
             print(f'{i} is not a prime number')
             continue
        for j in range(2,i):
            if i%j==0:
                print(f"{i} is not a prefect prime number ")
                break
        else:
            print(f'{i} is the perfect prime number ')
r=function(list(map(int, input('enter the numbers to make a list : ').split())))
print(r)