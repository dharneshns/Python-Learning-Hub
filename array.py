from array import *

vals = array('i', [5, 9, 8, 4, 2])

print(vals)


vals = array('i', [5, 9, -8, 4, 2])

print(vals.buffer_info())


vals = array('i', [5, 9, -8, 4, 2])
vals.reverse()
print(vals)



vals = array('i', [5, 9, -8, 4, 2])

for i in range(5):    
    print(vals[i])


vals = array('i', [5, 9, 8, 4, 2])

newArr = array(vals.typecode, (a for a in vals))
for e in newArr:
    print(e)
