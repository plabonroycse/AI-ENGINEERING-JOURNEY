def even(n):
    total=0
    for i in n:
        if i%2==0:
            total+=i
    return total
r=even(list(map(int, input('enter the numbers to make the summation of the even numbers : ').split())))
print(r)