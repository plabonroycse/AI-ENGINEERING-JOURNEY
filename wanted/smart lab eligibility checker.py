def student_data_logger():
    students=[]
    print("HSTU".center(20,"-"))
    while True:
        try:
            name=input("please enter your name : ")
            if name.lower()=="exit":
                break
            marks=list(map(int, input("please enter your marks : ").split()))
            if not marks:
                print("you have not entered any marks yet ")
                continue
            average=sum(marks)/len(marks)
            studentInfo={
                        "name"    : name,
                        "average" : average,
                        "status"  : "passs" if average>=40 else "failed"}
            students.append(studentInfo)
        except ValueError:
            print("the marks must be the numbers ")
    if students:
        with open("report.txt", "w") as file:
            file.write("hello your result is ready for you")
            for s in students:
                line = f"Name: {s['name']:<15} | Avg: {s['average']:>6.2f} | Status: {s['status']}\n"
                file.write(line)
        print("your report is ready")
    else:
        print("your are not recorded")
student_data_logger()