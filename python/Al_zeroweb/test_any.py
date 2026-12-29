
""" a = "abc"
b = 3
y = a + b

print ("pass")

try:
    a = "abc"
    b = 3
    y = a + b
except TypeError as e:
    print(type(e))
    print(e)

def ss():
    print("My work is pass")
ss()"""


""" def nameuser():
    name = input()
    if not name == "sohaib":
        raise NameError("Name user Error")
nameuser() """


"""print (Exception.mro())"""


# -- Iterable vs Iterator --
# ---------------------------------
# Iterable
# [1] Object Contains Data That Can Be Iterated Upon
# [2] Examples (String, List, Set, Tuple, Dictionary)
# ---------------------------------
# Iterator
# [1] Object Used To Iterate Over Iterable Using next() Method Return 1 Element At A Time
# [2] You Can Generate Iterator From Iterable When Using iter() Method
# [3] For Loop Already Calls iter() Method on The Iterable Behind The Scene
# [4] Gives "StopIteration" If There's No Next Element
# ---------------------------------


my_string = [12, 13, 14, 15]

char = iter(my_string)

i = 6
while i > -1:
    try:
        print(next(char))
        i -= 1
    except StopIteration :
        break