#testing printing
print("Welcome!")

#tetsing on using define function (def)

asking_for_greeting = input("Enter your name: ")

def greeting(name):
    if name == "":                   
        return "Hi, please insert your name."
    else:
        return "Hello"

print(greeting(asking_for_greeting), asking_for_greeting)