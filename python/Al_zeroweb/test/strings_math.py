""" Strings Methods in Python """

# len()

my_string = "Hello World"
print("string:", my_string) # prints Hello World
print("length:", len(my_string)) # prints 11

print ('\n')
# strip() & lstrip() & rstrip()

my_string = "   Hello World   "
print("word:", my_string) # prints    Hello World
print("stripped:", my_string.strip()) # prints Hello World
print("left stripped:", my_string.lstrip()) # prints Hello World
print("right stripped:", my_string.rstrip()) # prints Hello World

my_string = "#####Hello World#####"
print("stripped:", my_string.strip("#####")) # prints HelloWorld

my_string = "#@#@Hello World#@#@"
print("stripped:", my_string.strip("#@")) # prints Hello World

print ('\n')
# title()

my_string = "my name is sohaib abu musameh I am a student at 42 irbid university"
print("word:", my_string) # prints my name is sohaib abu musameh I am a student at 42 irbid university
print("title:", my_string.title()) # prints My Name Is Sohaib Abu Musameh I Am A Student At 42 Irbid University

print ('\n')
# capitalize()

my_string = "my name is sohaib abu musameh I am a student at 42 irbid university"
print("word:", my_string) # prints my name is sohaib abu musameh I am a student at 42 irbid university
print("capitalized:", my_string.capitalize()) # prints My name is sohaib abu musameh i am a student at 42 irbid university

print ('\n')
# zfill()

a, b, c = '1', '11', '11'
print("words : '1', '11', '111'") # prints words
print("zfilled: ",a.zfill(3))
print("zfilled: ",b.zfill(3))
print("zfilled: ",c.zfill(3))

print('\n')
# upper() & lower()

a = "sohaib"
b = "SOHAIB" 

print('A : ', a.upper())
print('B : ', b.lower())

print('\n')
# split / rsplit

print ("splet:-")
e = "sohaib abu musameh" # set -> list
str = """sohab
abu
musmaeh"""

print("e :",e.split())
print("e :",e.rsplit(' ', 1))
print("str with split :", e.split())
print("str with splitlines:",str.splitlines())

print('\n')
# center

e = "Omer"
print(e.center(8)) # pd Speces
print(e.center(8, "X"))

print('\n')
# count

x = "sohaib and sohaib and AB"
print(x.count("and"))
print(x.count("and", 0 , 6))
print(x.count("and", 0 , 17))
 
print('\n')
# swapcase

a = "Sohaib Abu Musameh"
b = "sHAIB aBU mUSAMEH"

print(a.swapcase())
print(b.swapcase())

print('\n')
# startswith / endswith

x = "I Love Python"

print(x.startswith("I"))
print(x.startswith("I", 1, 12))
print(x.endswith("n"))
print(x.endswith("n", 0, 11))

print ('\n')
# index / find

x = "I Love Python"

print(x.index("P")) # return index
""" print(x.index("P", 0, 7)) # return error """
print(x.find("P")) # return index
print(x.find("P", 0, 7)) # return -1

print('\n')
# rjust / ljust

str = "Omer"

print(str.rjust(8))
print(str.rjust(8, '#'))
print(str.ljust(8))
print(str.ljust(8 , "#"))

# expindtabs

str = "Hello\tWorld\tI\tLove\tPython"

print(str.expandtabs(4))

print('\n')
# is##()

a = "Sohaib"
b = "sohaib"

print(a.isdigit())
print(a.istitle())
print(b.isupper())
print(b.islower())

# replace

str = "one tow three fore five"

print(str.replace("three", "3"))


#print(str.join())

# calss

class Member:

    def __init__(self) :
        
        print("A New Member Has Beem Added")
Member()

# part2

class Member:
    pass