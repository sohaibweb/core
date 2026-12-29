class Sohaib:
    pass

class Person:
    def __init__(self, name, age, height):
        print(vars(self))
        self.name = name
        print(vars(self))
        self.age = age
        print(vars(self))
        self.height = height
        print(vars(self))
    #def __str__(self):
    #   return f"Person :{self.name},{self.age}"

p = Person("sohaib", 20, 173)
print(p)
