# Program to find the greatest among three numbers
x = int(input("Enter a number: "))
y = int(input("Enter another number: "))
z = int(input("Enter a third number: "))
if x > y and x > z:
    print(x, "is the greatest among the three numbers.")
elif y>x and y> z :
    print(y,"is the greatest among the three numbers.") 
else:
    print(z,"is the greatest among the three numbers.")