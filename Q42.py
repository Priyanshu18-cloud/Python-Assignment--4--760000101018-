def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b if b != 0 else "Cannot divide by zero"

print("Add:", add(10, 5), "Sub:", sub(10, 5), "Mul:", mul(10, 5), "Div:", div(10, 5))
