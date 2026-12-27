import numpy as np

exp = np.array([200,300,150,1000,230,550,750])

print("-----Personal Expense Tracker-----")
print("Total weekly exp: ",exp.sum())

print("Avg daily exp :",round(exp.mean()))

print("highest of the week :",exp.max())
print("lowest of the week  :",exp.min())

exceeded = exp > 500
print("Exp exceeded above ₹500 :",exceeded.sum())

print("Exp of first 3 days :",exp[:3])

print("Exp low to high :",np.sort(exp))

total = exp.sum()
if total > 3000:
    print("weekly spending exceeded ₹3,000")
else:
    print("weekly spending didnot exceede ₹3,000")