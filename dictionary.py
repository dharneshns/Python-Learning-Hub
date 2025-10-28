data = {1:'Dharnesh', 2:'Kumar', 3:'Python'}
print(data)
print(data[3])
print(data.get(2))
print(data.get(1,'Not Found'))
keys = ['a', 'b', 'c']
values = ['Apple', 'Ball', 'Cat'] 
data = dict(zip(keys, values))
print(data)
print(data['b'])
del data['a']
print(data)