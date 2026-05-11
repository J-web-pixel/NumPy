#Slicing Arrays
import numpy as np

arr=np.array([10,20,45,30,100,60])

print("variable_name[start_index : end_index]")
print("Element at start_index included and element at end_index excluded")

print(f"Slicing array from index 1 to index 5: {arr[1:5]}")
