import numpy as np

exp = np.array([200,300,150,1000,230,550,750])

print("-----Personal Expense Tracker-----")
print("Total weekly exp: ",exp.sum())

print("Avg daily exp :",round(exp.mean()))

print("highest of the week :",exp.max())
print("lowest of the week  :",exp.min())