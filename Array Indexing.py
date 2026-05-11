#Accessing elements in arrays
import numpy as np

arr1 = np.array([10,50,7,2,68,102])

print(f"First element from the array is: {arr1[0]}")
print(f"Last element from the array is: {arr1[-1]}")

print(f"Sum of third element and fifth element is: {arr1[2]+arr1[4]}")

print(f"Sum of second element and fourth element is: {arr1[1]+arr1[3]}")

arr2 = np.array([
    [10,20,40,50],
    [22,57,80,10]
    ])

print("\n")
print("============Syntax to access element from 2-D array: variable_name[row_index, column_index]===================")
print("\n")

print(f"Accessing 2nd row's 3rd element from 2-D array: {arr2[1,3]}")
print(f"Accessing 1st row's 4th element from 2-D Array: {arr2[0,3]}")
print(f"Accessing 2nd row's 1st element from 2-D Array: {arr2[1,0]}")
print(f"Accessing 1st row's 1st element from 2-D Array: {arr2[0,0]}")

arr3 = np.array([
    [
        [10,34,56],
        [45,29,11]
        ],
    [
        [100,32,95],
        [105,22,75]
        ]
    ])

print("\n")
print("===================Syntax to access element from 3-D array: variable_name[table_index, row_index, column_index]============")
print("\n")

print(f"Accessing 1st table's 2nd row's 3rd element from 3-D Array: {arr3[0,1,2]}")
print(f"Accessing 2nd table's 1st row's 2nd element from 3-D Array: {arr3[1,0,1]}")
print(f"Accessing 1st table's 2nd row's 1st element from 3-D Array: {arr3[0,1,0]}")
print(f"Accessing 2nd table's 2nd row's 2nd element from 3-D Array: {arr3[1,1,1]}")
