from numpy import *

#arr1 = array([
 #               [1,2,3,6],
  #              [4,5,6,9],
           #])

#print(arr1.dtype)
#print(arr1.ndim)
#print(arr1.shape)
#print(arr1.size)
#arr2 = arr1.flatten()
#arr3 = arr1.reshape(2,2,3)
m1 = matrix('1,2,3;6,4,5;1,6,9')
m2 = matrix('1,2,3;4,5,6;7,8,9')
#print(diagonal(m))
#print(m.min())
#print(m.max())
m3 = m1 * m2
print(m3)
