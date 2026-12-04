while True:
    def function(num):
        if num>0:
            return "positive"
        elif num<0:
            return "negative"
        elif num==0:
            return 'zero'
    print(function(int(input("Enter the number to check : "))))