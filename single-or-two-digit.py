# single or two digit or more then two digit
a=int(input("enter a number:"))
if a<10:
    print("the number is a single digit")
elif a<100:
    print("the number is a two digit")
else:
    print("the number is more than two digit")