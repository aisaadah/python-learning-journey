"""
Day 2: 30 Days of python programming
"""

#Exercise: Level 1

# Declare a first name variable and assign a value to it
first_name = "John"
# Declare a last name variable and assign a value to it
last_name = "Legend"
# Declare a full name variable and assign a value to it
full_name = first_name + " " + last_name
# Declare a country variable and assign a value to it
country = "CANADA"
# Declare a city variable and assign a value to it
city = "Toronto"
# Declare an age variable and assign a value to it
age = 30
# Declare a year variable and assign a value to it
year = 2026
# Declare a variable is_married and assign a value to it
is_married = False
# Declare a variable is_true and assign a value to it
is_true = True
# Declare a variable is_light_on and assign a value to it
is_light_on = True
#Declare multiple variable on one line
a, b, c = 1,2,3


#Exercise: Level 2

# 1. Check the data type of all your variables using type() built-in function

print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(a))
print(type(b))
print(type(c))

# 2. Using the len() built-in function, find the length of your first name

print(len(first_name))

# 3. Compare the length of your first name and your last name

if len(first_name) > len(last_name):
    print("First name is the longest: ", len(first_name))
elif len(last_name) > len(first_name):
    print("Last name is the longest: ", len(last_name))
else:
    print("Both same length")

# 4. Declare 5 as num_one and 4 as num_two
num_one = 5
num_two = 4

# 5. Add num_one and num_two and assign the value to a variable total

total = num_one + num_two

# 6. Subtract num_two from num_one and assign the value to a variable diff

diff = num_two - num_one

# 7. Multiply num_two and num_one and assign the value to a variable product

product = num_two * num_one

# 8. Divide num_one by num_two and assign the value to a variable division

division = num_one/num_two

# 9. Use modulus division to find num_two divided by num_one and assign the value to a variable remainder

remainder = num_two%num_one

# 10. Calculate num_one to the power of num_two and assign the value to a variable exp

exp = num_one**num_two

# 11. Find floor division of num_one by num_two and assign the value to a variable floor_division

floor_division = num_one//num_two

"""
12. The radius of a circle is 30 meters.
    i. Calculate the area of a circle and assign the value to a variable name of area_of_circle
    ii. Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
    iii. Take radius as user input and calculate the area.
"""

r = 30

area_of_circle = 3.14 * r**2
print("Area of circle with radius 30 meters is: ", area_of_circle)

circum_of_circle = 2 * 3.14 * r
print("The circumference of circle with radius 30 meters is: ", circum_of_circle)

r_from_user = input("Enter the radius of a circle: ")

area_of_circle_user = 3.14 * float(r_from_user)**2
print("Area of circle with radius ", r_from_user, " meters is: ", area_of_circle_user)

# 13. Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names

first_name_user = input("Enter your first name: ")
last_name_user = input("Enter your last name: ")
country_user = input("Enter your country: ")
age_user = input("Enter your age: ")

print("Your detail is: " , first_name_user, last_name_user, country_user, age_user)