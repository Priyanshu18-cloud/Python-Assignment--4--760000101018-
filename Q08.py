import math

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

gcd_val = math.gcd(a, b)
lcm_val = math.lcm(a, b)

print("GCD:", gcd_val)
print("LCM:", lcm_val)
