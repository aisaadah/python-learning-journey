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

print(f"The area of the triangle is: {area}\n\n")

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

print(f'The perimeter of the triangle is {perimeter}\n\n')

# 6. Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))

length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))

area = length * width

perimeter = 2 * (length + width)

print(f"The area of the rectangle is: {area}")
print(f"The perimeter of the rectangle is: {perimeter}\n\n")

# 7. Get radius of a circle using prompt. Calculate the area (area = pi x r x r) and circumference (c = 2 x pi x r) where pi = 3.14.

radius = float(input("Enter your circle radius: "))
pi = 3.14

area_of_circle = pi * radius * radius
circumference = 2 * pi * radius

print(f"The area of the circle is: {area_of_circle}")
print(f"The circumference of the circle is: {circumference}\n\n")

# 8. Calculate the slope, x-intercept and y-intercept of y = 2x-2

x = float(input("Enter your X-intercept: "))
slope = 2

y = (slope * x) - slope

print(y)

# 9. Slope is m = (y2-y1)/(x2-x1). Find the slope between point (2, 2) and point (6,10)

y1 = 2
y2 = 10
x1= 2
x2= 6

slope2 = (y2-y1) / (x2-x1)

euclidean = ((x2-x1)**2 + (y2-y1)**2)**0.5 # d = sqrt (x2-x1)^2 + (y2-y1)^2)

print(f"The slope between point (2, 2) and point (6,10) is: {slope2}\n\n")

# 10. Compare the slopes in tasks 8 and 9.

if slope > slope2:
    print("The slope in task 8 is greater than the slope in task 9.")
elif slope < slope2:
    print("The slope in task 9 is greater than the slope in task 8.")
else:
    print("The slopes in task 8 and task 9 are equal.\n\n")

# 11. Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.

x = float(input("Enter a value for x: "))

y = (x**2) + (6 * x) + 9

print(f"The value of y for x = {x} is: {y}\n\n")

# 12. Find the length of 'python' and 'dragon' and make a falsy comparison statement.

dragon_len = len('dragon')
python_len = len('python')

if dragon_len != python_len:
    print("The lengths of 'python' and 'dragon' are not equal.")
else:
    print("The lengths of 'python' and 'dragon' are equal.\n\n")

# 13. use 'and' operator to check if 'on' is found in both 'python' and 'dragon'

if 'on' in 'python' and 'on' in 'dragon':
    print("'on' is found in both 'python' and 'dragon'.\n\n")
else:
    print("'on' is not found in both 'python' and 'dragon'.\n\n")

# 14. I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.

sentence = "I hope that this course is not full of jargon"

if 'jargon' in sentence:
    print("Yes, there is a 'jargon' in the sentence.\n\n")
else:
    print("No, there is no 'jargon' in the sentence.\n\n")

# 15. There is no 'on' in both dragon and python

if 'on' not in 'python' and 'on' not in 'dragon':
    print("There is no 'on' in both 'python' and 'dragon'.\n\n")
else:
    print("There is an 'on' in either 'python' or 'dragon'.\n\n")

# 16. Find the length of the text python and convert the value to float and convert it to string

python_len = len('python')
python_len_float = float(python_len)
python_len_str = str(python_len_float)

print(f"The length of 'python' is : {python_len}, as a float: {python_len_float}, as string: {python_len_str}\n\n")

# 17. Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?

number = float(input("Enter a number: "))

number_is_even = number % 2 == 0

if number_is_even:
    print(f"The number {number} is even.\n\n")
else:
    print(f"The number {number} is odd.\n\n")