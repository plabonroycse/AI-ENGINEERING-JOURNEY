from abc import ABC, abstractmethod


# ==========================================
# 1. Abstract Class + Encapsulation
# ==========================================

class Employee(ABC):

    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary       # Private Attribute

    # Abstract Method
    @abstractmethod
    def work(self):
        pass

    # Getter
    @property
    def salary(self):
        return self.__salary

    # Setter
    @salary.setter
    def salary(self, value):
        if value > 0:
            self.__salary = value
        else:
            print("Salary must be greater than 0")


# ==========================================
# 2. Manager Class
# Basic Inheritance + Method Overriding
# ==========================================

class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)   # super()
        self.team_size = team_size

    def work(self):
        print(f"{self.name} is managing the team")


# ==========================================
# 3. Developer Class
# Basic Inheritance + Method Overriding
# ==========================================

class Developer(Employee):

    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def work(self):
        print(f"{self.name} is writing {self.language} code")


# ==========================================
# 4. BonusMixin
# ==========================================

class BonusMixin:

    def calculate_bonus(self):
        bonus = self.salary * 0.10
        print(f"{self.name}'s bonus is ${bonus}")


# ==========================================
# 5. Multiple + Multilevel Inheritance
# ==========================================

class SeniorDeveloper(Developer, BonusMixin):

    def __init__(self, name, salary, language, experience):
        super().__init__(name, salary, language)
        self.experience = experience

    # Method Overriding
    def work(self):
        print(
            f"{self.name} is designing advanced "
            f"{self.language} systems"
        )


# ==========================================
# 6. Object Creation
# ==========================================

manager = Manager(
    "John",
    5000,
    10
)

developer = Developer(
    "Alex",
    4000,
    "Python"
)

senior_developer = SeniorDeveloper(
    "David",
    7000,
    "Python",
    5
)


# ==========================================
# 7. Normal Method Call
# ==========================================

print("----- Individual Work -----")

manager.work()
developer.work()
senior_developer.work()


# ==========================================
# 8. Getter
# ==========================================

print("\n----- Salary Getter -----")

print(manager.salary)
print(developer.salary)
print(senior_developer.salary)


# ==========================================
# 9. Setter
# ==========================================

print("\n----- Salary Setter -----")

manager.salary = 5500

print("Updated Manager Salary:", manager.salary)


# ==========================================
# 10. Bonus Method
# Multiple Inheritance
# ==========================================

print("\n----- Bonus -----")

senior_developer.calculate_bonus()


# ==========================================
# 11. Polymorphism
# ==========================================

print("\n----- Polymorphism -----")

employees = [
    manager,
    developer,
    senior_developer
]

for employee in employees:
    employee.work()


# ==========================================
# 12. MRO
# ==========================================

print("\n----- MRO -----")

print(SeniorDeveloper.mro())