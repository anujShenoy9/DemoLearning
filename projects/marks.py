# - Store marks of 10 students in a NumPy array.
# - Calculate average marks.
# - Find highest and lowest marks.
# - Count students who passed.
# - Sort marks in ascending order.
# - Calculate the standard deviation.

import numpy as np

marks = np.array([63, 18, 87, 42, 95, 31, 76, 54, 29, 81])
passing_marks = 33

print("AVG of class marks : ", marks.mean())

print("highest marks : ", marks.max())
print("lowest marks : ", marks.min())

passed = marks >= passing_marks
print(passed.sum())

print("sorting marks in ascending order",np.sort(marks))

print("std dev : ", round(marks.std(),2))