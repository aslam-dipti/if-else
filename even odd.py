user_number = int(input("Enter a number: "))
if user_number % 2 == 0: 
    print("The number is even.")
else:
    print("The number is odd.")


    light = input("enter a traffic light color: ")
    if light == "red":
        print("Stop")
    elif light == "yellow":
        print("Caution")
    elif light == "green":
         print("Go")
    else:
        print("Invalid traffic light color.")
        age = int(input("Enter your age: "))
        print("You are a child." if age <= 18 else "You are an adult.")
