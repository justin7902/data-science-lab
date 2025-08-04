import numpy as np

arr1=np.array([1,2,3,4,5,7,8,9])
print(arr1)

arr2=np.array(42)
print(arr2)

arr3 = np.array([1,2,3,4,5])
print(arr3)

arr4 = np.array([[1,2,3,7,8],[4,5,6,3,9]])
print(arr4)

arr5 = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(arr5)

print(arr1[0])
print(arr1[2])

print("2 nd element on 1st row:", arr4[0,1])

print("5 nd element on 1st row:", arr4[1,4])


print(arr1[1:5])

print(arr1[5:])

print(arr4[0:1,0:4])

print(arr4[0][1])

arr5=np.array([[1,2,3,4],[5,6,7,8]])
print(arr5)
print(arr5[0,:2])

print(arr5[0:,:2])
print(arr5[0:,1:3])

print(arr5[0:,2:4])
print(arr5[1:,2:])
