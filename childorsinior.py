# Program to determine if a person is a child, teenager, adult, or senior citizen based on age
age = int(input("Enter your age: "))
if age < 12 and age > 1:
    print("You are a child.")
elif age < 18 and age >= 12:
    print("You are a teenager.")
elif age > 18 and age < 60:
    print("You are an adult.")
elif age >= 60:
    print("You are a senior citizen.")
else:
    print("Invalid age entered.")