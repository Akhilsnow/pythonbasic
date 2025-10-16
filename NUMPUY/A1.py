import numpy

print(numpy.__version__)
 
arr=numpy.array([1,2,3,4,5])
print(arr)
# output   [1 2 3 4 5]

import numpy as np

list_data = [1,2,3,4,5]

array_data = np.array([1,2,3,4,5])

print('python list:',list_data)
print('numpy array:',array_data)

# output
# python list: [1, 2, 3, 4, 5]
# numpy array: [1 2 3 4 5]

print(array_data*2)
# output [ 2  4  6  8 10]

# 0D array(scalars) - a single value inside a array (output 42)

import numpy as np
arr=np.array(42)
print(arr)

# 1D array - contain multiple scalar values (output [1 2 3 4 5])
import numpy as np
arr=numpy.array([1,2,3,4,5])
print(arr)

# 2D array 
import numpy as np
arr=numpy.array([[1,2,3],[4,5,6]])
print(arr)

# output
# [[1 2 3]
#  [4 5 6]]

# 3D array
import numpy as np
arr=numpy.array([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])
print(arr)

# output
# [[[1 2 3]
#   [4 5 6]]

#  [[1 2 3]
#   [4 5 6]]]

import numpy as np
a=np.array(42)
b=np.array([1,2,3])
c=np.array([[1,2,3],[4,5,6]])
d=np.array([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])

print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

import numpy as np
arr=np.array([1,2,3,4])
print(arr.dtype)

arr1=np.array([1.1,2.1,3.1,4.1])
print(arr1.dtype)

arrfoat=arr.astype(float)
print(arr)
print('numbers of dimension:',arr.ndim)
print(arrfoat)

# output
# int64
# float64
# [1 2 3 4]
# numbers of dimension: 1
# [1. 2. 3. 4.]

import numpy as np
arr=np.array([10,20,30])
print(f"orginal array{arr}")
print(f"add 5 :{arr+5}")
print(f"multiply by 2:{arr*2}")
print(f"square :{arr**5}")
print(f"divide by 5 :{arr/5}")
print(f"subtract 5 :{arr-5}")

# output
# orginal array[10 20 30]
# add 5 :[15 25 35]
# multiply by 2:[20 40 60]
# square :[  100000  3200000 24300000]
# divide by 5 :[2. 4. 6.]
# subtract 5 :[ 5 15 25]

import numpy as np
arr=np.array([10,20,30,40,50])

print(f"first element: {arr[0]}")
print(f"third element: {arr[2]}")
print(f"last element: {arr[-1]}")
print(f"second last element: {arr[-2]}")

# output
# first element: 10
# third element: 30
# last element: 50
# second last element: 40

