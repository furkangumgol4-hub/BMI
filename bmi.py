import sys

if len(sys.argv) != 3:
    print("Usage: python bmi_calculator.py <weight_kg> <height_m>")
    sys.exit(1)

try:
    weight = float(sys.argv[1])
    height = float(sys.argv[2])
except ValueError:
    print("Error: Please enter numeric values for weight and height.")
    sys.exit(1)

if weight <= 0 or height <= 0:
    print("Error: Weight and height must be greater than zero.")
    sys.exit(1)

bmi = weight / (height * height)

print("Weight:", weight, "kg")
print("Height:", height, "m")
print("BMI:", round(bmi, 2))
