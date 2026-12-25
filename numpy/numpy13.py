import numpy as np

# a = np.array([1,2,3])
# b = np.array([0,10,20])
# print(a@b)

a = np.array([[2,1],
              [1,3]])
b = np.array([5,10])
x = np.linalg.solve(a,b)
print(x) #Solve 2x + y = 5 and x + 3y = 10:

v = np.array([3, 4])
print(np.linalg.norm(v))#lngth of vector