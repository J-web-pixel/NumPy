import numpy as np

#0-D Array
arr = np.array(42)
print(f"O-D Array: {arr}")
print(f"Dimension of arr is: {arr.ndim}")
print("\n")

#1-D Array
arr1 = np.array([10,30,50,80])
print(f"1-D Array: {arr1}")
print(f"Dimension of arr1 is: {arr1.ndim}")
print("\n")

#2-D Array
arr2 = np.array([[10,20,30],[80,70,60]])
print(f"2-D Array: {arr2}")
print(f"Dimension of arr2 is: {arr2.ndim}")
print("\n")

#3-D Array
arr3 = np.array([[[1,2,3],[4,5,6],[7,8,9]]])
print(f"3-D Array: {arr3}")
print(f"Dimension of arr3 is: {arr3.ndim}")
print("\n")

#Create array with 10 dimensions
arrn = np.array([1,2,3,4], ndmin=10)
print(f"10-D Array: {arrn}")
print(f"Dimension of arrn is: {arrn.ndim}")
print("\n")

#Create an array with 20 dimension
arrn1 = np.array([20,30,20], ndmin=20)
print(f"20-D Array: {arrn1}")
print(f"Dimension of arrn2 is: {arrn1.ndim}")
