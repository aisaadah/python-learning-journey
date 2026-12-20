"""
Day 3 - Operators
"""

# 1. Declare your age as integer variable

age = 20

# 2. Declare your height as float variable

height = 160.0

# 3. Declare a variable that store a complex number

complex_number = 3 + 4j

""" 
4. Write a script that prompts the user to enter base and height of the triangle and calculate an area of this triangle (area = 0.5 x b x h).
    Enter base: 20
    Enter height: 10
    The area of the triangle is 100
"""
base = float(input("Enter the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))

area = 0.5 * base * height

print(f"The area of the triangle is: {area}")

"""
5. Write a script that prompts the user to enter side a, side b, and side c of the triangle. Calculate the perimeter of the triangle (perimeter = a + b + c).
    Enter side a: 5
    Enter side b: 4
    Enter side c: 3
    The perimeter of the triangle is 12
"""

sideA = input("Enter side a: ")
sideB = input("Enter side b: ")
sideC = input("Enter side c: ")
perimeter = float(sideA) + float(sideB) + float(sideC)

print(f'The perimeter of the triangle is {perimeter}')

# 6. Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))

length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))

area = length * width

perimeter = 2 * (length + width)

print(f"The area of the rectangle is: {area}")
print(f"The perimeter of the rectangle is: {perimeter}")