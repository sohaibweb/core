class Student:
    def __init__(self, name : str, grade : int) -> None:
        self.name = name
        self.grade = grade
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)
    
    def is_passing(self):
        if self.grade >= 50:
            return True
        else: return False
    
    def __str__(self):
        return f"{self.name}, grade : {self.grade}"
    
    def __repr__(self):
        return f"Student('{self.name}', {self.grade})"

s1 = Student("Sara", 85)
s2 = Student("Ahmad", 40)

s1.add_course("Math")
s1.add_course("Physics")

print(s1)                  # سارة، العلامة: 85
print([s1, s2])            # [Student('Sara', 85), Student('Ahmad', 40)]
print(s1.courses)          # ['Math', 'Physics']
print(s1.is_passing())     # True
print(s2.is_passing())     # False
print(s2.courses)          # []
