import math

try:
    number = float(input("Enter a number: "))
except ValueError:
    print("Please enter a valid number.")
else:
    if number < 0:
        print("The square root is not defined for negative real numbers.")
    else:
        print(f"Square root: {math.sqrt(number)}")

    if number <= 0:
        print("The natural logarithm is defined only for positive numbers.")
    else:
        print(f"Natural logarithm: {math.log(number)}")

    print(f"Sine (radians): {math.sin(number)}")
