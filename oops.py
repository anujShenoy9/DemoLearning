try:
    a = int(input("enter your no: "))
    b = int(input("enter your no: "))
    print(a/b)
except ValueError:
    print("enter actual no's ")
except ZeroDivisionError:
    print("0 cant be div by any of these")