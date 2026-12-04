def function(n):
    visited=[]
    for i in n:
        if i not in visited:
            print(i,"-",n.count(i))
            visited.append(i)
    return visited
r=function(list(map(int, input('enter the numbers to make a list : ').split())))
print(r)