import numpy as np

a = np.array([[1,2,3],
              [4,5,6]])
b = np.array([10,20,30])
# print(a+b)

c = np.array([1,2,3,4,5])
# print(c.sum())
# print(c.mean())
# print(c.min())
# print(c.max())

# print(c.std())
# print(c.var())
# print(np.median(c))  
# print(c.prod())     
# print(c.argmin())    
# print(c.argmax())    
# print(c.cumsum()) 

d = np.array([[1,2,3],
              [4,5,6]])
print(d.sum())
print(d.sum(axis=0))
print(d.sum(axis=1))