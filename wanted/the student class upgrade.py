
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
   
    def get_average(self):
        return sum(self.marks) / len(self.marks)
    
   
    def get_status(self):
        avg = self.get_average()
        return "PASS" if avg >= 40 else "FAIL"

# ধাপ ২: মেইন ফাংশন
def student_data_logger():
    students_list = [] # এখানে স্টুডেন্ট অবজেক্টগুলো জমা থাকবে
    print(" HSTU OOP Portal ".center(40, "="))

    while True:
        try:
            name = input("\nEnter name (or 'exit'): ")
            if name.lower() == "exit":
                break
                
            marks = list(map(int, input(f"Enter marks for {name}: ").split()))
            
            # ডিকশনারির বদলে অবজেক্ট তৈরি করা (সবচেয়ে গুরুত্বপূর্ণ ধাপ)
            new_student = Student(name, marks)
            students_list.append(new_student)
            
        except ValueError:
            print("❌ Invalid input! Please enter numbers.")

    # ধাপ ৩: ফাইলে সেভ করা
    if students_list:
        with open("oop_report.txt", "w") as file:
            file.write("HSTU ACADEMIC REPORT (OOP VERSION)\n" + "-"*40 + "\n")
            
            for s in students_list:
                # খেয়াল করো: এখানে s['name'] এর বদলে s.name ব্যবহার হচ্ছে
                avg = s.get_average()
                line = f"Name: {s.name:<15} | Avg: {avg:>6.2f} | Status: {s.get_status()}\n"
                file.write(line)
        
        print("\n✅ Report generated successfully in 'oop_report.txt'")
    else:
        print("No data recorded.")

# প্রোগ্রাম শুরু করা
student_data_logger()