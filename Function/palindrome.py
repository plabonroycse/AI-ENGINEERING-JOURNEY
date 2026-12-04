def function(n):
    for i in n:
        a=str(i)[::-1]
        if str(i)==a:
            print(f"{i} is a palindrome number ")
        else:
            print(f'{i} is not the palindrome number ')
function(list(map(int, input('enter the nunber to make a list : ').split())))