def is_even(n):
    return n % 2 == 0

num = int(input("Enter an integer: "))
print("Even" if is_even(num) else "Odd")
