import sys
import math

def area(r):
    return math.pi * r * r

def circumference(r):
    return 2 * math.pi * r

if __name__ == "__main__":
    try:
        r = float(sys.argv[1])
    except IndexError:
        r = float(input("Enter radius: "))

    print("Area:", area(r))
    print("Circumference:", circumference(r))

