a = 10
print(id(a))
def some():
    
    a = 8
    x = globals()['a']
    print(id(x))
    print("inside",a)

    globals()['a'] = 15

some()

print("outside",a)