import numpy as np
a = np.arange(12)          # [0 1 2 ... 11], shape (12,)
print(a.reshape(3, 4))
print(a.reshape(2, 6))
print(a.reshape(2, 2, 3).shape)   # (2, 2, 3)
a = np.arange(12)

print(a.reshape(3, -1).shape)    # (3, 4)
print(a.reshape(-1, 6).shape)    # (2, 6)
print(a.reshape(-1, 1).shape)    # (12, 1)  -> column vector
print(a.reshape(1, -1).shape)    # (1, 12)  -> row vector