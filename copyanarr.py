from numpy import *

arr1 = array([1,2,3,4,5])
#arr2 = array([6,7,8,9,10])
#arr3 = arr1 + arr2
#print(sin(arr1))
#print(log(arr1))
#print(sqrt(arr1))
#print(max(arr1))
#print(min(arr1))
#print(sum(arr1))
#print(concatenate([arr1,arr2]))
#arr2 = arr1.view()
arr2 = arr1.copy()

arr1[2] = 8

print(arr1)
print(arr2)

print(id(arr1))
print(id(arr2))