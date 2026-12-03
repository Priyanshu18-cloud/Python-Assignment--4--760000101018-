# Demonstrates package-style multi-module structure in a single standalone file
def module_a_greet(name):
    return f"Module A says hi to {name}"

def module_b_add(a, b):
    return a + b

print(module_a_greet("Priyanshu"))
print("Module B sum:", module_b_add(12, 8))
