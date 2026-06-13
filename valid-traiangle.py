# check whether a triangle is valid based on its three angles.
a = int(input("Enter first angle: "))
b = int(input("Enter second angle: "))
c = int(input("Enter third angle: "))
if a + b + c == 180:
    print("The triangle is valid.")
else:
    print("The triangle is not valid.")