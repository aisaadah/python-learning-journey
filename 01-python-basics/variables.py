#varibles

# Background: Asks for user input including; name, age, phone number, address, DOB, Place of birth, email. Then printing it

name = input("Your name:")
age = input("Your age:")
tel = input("Your tel:")
address = input("Your address:")
DOB = input("Your Date of Birth:")
POB = input("Your Place of Birth:")
email = input("Your email:")

#conclude in one variable
person_info = {
    'name': name,
    'age': age,
    'tel': tel,
    'address': address,
    'DOB': DOB,
    'POB': POB,
    'email': email
}

#multi print value
print("Hello", name, age, tel, address)

#single print value
print(DOB)
print(POB)
print(email)

#print all in one variable
print(person_info)