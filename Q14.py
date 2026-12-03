def square_and_cube(n):
    return n ** 2, n ** 3

num = float(input("Enter a number: "))
sq, cb = square_and_cube(num)
print("Square:", sq, "| Cube:", cb)
