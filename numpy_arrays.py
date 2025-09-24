#numpy:
#Numpy(Numerical python) is a python library used for scientific and mathematical computing

import numpy as np 
a = np.array([1,2,3,4,5,6])
print(a)

#2D array:
A2D = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(A2D)
print(A2D.ndim)
print(A2D.shape)
print(A2D.size)
print(A2D.dtype)
#zeros
print(np.zeros(69))
#ones
print(np.ones(87))
#arange
print(np.arange(1,11,1))
print(np.arange(0,11,2))
#linspace
print(np.linspace(0,1,6))
#mathematical operations:
A=np.array([1,2,3,4,5])
L=[1,2,3,4,5]
print(A+6)
print(A*3)
print(A-3)
print(A/4)
print(A//4)
print(A**2)

#AGGREGATE FUNCTIONS:
A=np.array([1,2,3,4,5])
print(np.sum(A))
