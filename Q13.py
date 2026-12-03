import math

def circle_area(radius):
    return math.pi * radius * radius

r = float(input("Enter radius: "))
print("Area of circle:", circle_area(r))
