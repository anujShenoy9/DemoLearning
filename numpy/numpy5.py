import numpy as np
a = np.arange(12)          # [0 1 2 ... 11], shape (12,)
print(a.reshape(3, 4))
print(a.reshape(2, 6))
print(a.reshape(2, 2, 3).shape)   # (2, 2, 3)