def sum_of_digits(n):
    total = 0
    num = abs(n)
    while num > 0:
        total += num % 10
        num //= 10
    return total

val = int(input("Enter an integer: "))
print("Sum of digits:", sum_of_digits(val))
