a = 5
b = 7
temp = a      #using a temporary variable
a = b
b = temp
print(a)
print(b)

x = 10
y = 20
x = x + y   #without using a temporary variable
y = x - y
x = x - y
print(x)
print(y)

c = 15
d = 25
c, d = d, c   #using tuple unpacking
print(c)
print(d)

u = 12
v = 24
u = u ^ v      #using bitwise XOR operator
v = u ^ v
u = u ^ v
print(u)
print(v)