# try:
#     a = int(input("enter your no: "))
#     b = int(input("enter your no: "))
#     print(a/b)
# except ValueError:
#     print("enter actual no's ")
# except ZeroDivisionError:
#     print("0 cant be div by any of these")

# try:
#     n = int(input("number "))
#     print(n)
# except ValueError:
#     print("eneter a actual no")
# else:
#     print("you entered ",n)
# finally:
#     print("done")

#List Comprehension
box = []
for i in range(1,6):
    box.append(i*i)
print(box)