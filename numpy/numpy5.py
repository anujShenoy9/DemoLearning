import numpy as np
a = np.arange(12)          # [0 1 2 ... 11], shape (12,)
print(a)
print(a.reshape(3,4))
print(a.reshape(3, -1).shape) 