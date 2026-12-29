""" class Plant: 
#   self.a = 3    
    def show(self):
        return "sohaib"
    @staticmethod
    def ss(a):
        return a * 3 - 4
plant = Plant()
# print(plant.show)
p = Plant()
print(p.ss(4))



class BaseException:
    pass

class Exception(BaseException):
    pass

# issubclass() what is this ???

class A:
    def show(self):
        print("A")


class B:
    def show(self):
        print("B")


class C(A, B):
    pass

print(C.mro())
 """

class Error(Exception):
    pass

def ss(name : str = "name not found" ):
    try:
        n == "sohaib"
    except ValueError as e:
        print(e)
    except NameError as e:
        print(e)
ss("so")
print()
try:
    raise ValueError("sohaib abu Musameh" "ss")
except ValueError as e:
    print(e)
    e.add_note("this is my Error")
    print(e.args[0])
    print(type(e))
    print(type(e).__name__)