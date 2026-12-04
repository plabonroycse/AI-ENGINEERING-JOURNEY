import math
def generate_report():
    print("HSTU Academic Report Generator".center(60, "*"))
    try:
        name=input("please enter of your name : ")
        marks=list(map(int,(input("please enter your subject marks : ").split())))
        average=sum(marks)/len(marks)
        status= "passed" if average>=40 else "failed"
        print("your report card".center(40, "*"))
        report=(f"""
        -------------------------
        NAME    : {name}
        AVERAGE : {average:.2f}
        STATUS  : {status}
        ------------------------""")
        print(report)
        with open("grade_report.txt", "w") as file:
            file.write(report + "\n")
    except ValueError:
        print("you have entered the wrong information here so try again leter ")
generate_report()