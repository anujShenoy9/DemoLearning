def calc(a, op, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return f"cannot divide {a} by 0"
        return a / b
    else:
        return "invalid op"

while True:
    try:
        a = float(input("enter no: "))
        op = input("enter op like ( + , - , / , * ): ")
        b = float(input("enter no: "))
        print("Result:", calc(a, op, b))
    except ValueError:
        print("enter valid no")

    if input("Again? (y/n): ").lower() != "y":
        break