def add(a, b):
    c = a + b         #formal argument
    print(c)

add(5, 7)

#def person(name, age):
def person(name, age = 18):   #default argument
    print(name)           
    print(age)

person("Dharnesh", 25)         #positional argument
#person(age=21, name="Dharnesh")   #keyword argument

def add(x, *y):
    
    z = x
    for i in y:
        z += i

    print(z)

add(5, 34, 23, 12)   #variable length argument

