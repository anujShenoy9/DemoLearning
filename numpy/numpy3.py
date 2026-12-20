import numpy as np

# Array Indexing
a = np.array([1, 2, 3, 4, 5])
print(a[0])

b = np.array([[1, 2],
              [3, 4],
              [5, 6]])

print(b[1, 0])

c = np.array([[[1, 2], [3, 4]],
              [[5, 6], [7, 8]]])    

print(c[0, 1, 1])   
print(c[1, 0, 1])   