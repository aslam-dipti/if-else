# number multiple of 3 and 7
num = int(input("enter a number:"))
if num % 3 == 0 and num % 7 == 0:
    print(num, "the number is a multiple of 3 and 7")
else:
    print(num, "the number is not a multiple of 3 and 7")

