#grading
marks = int(input("Enter the marks: "))
if marks >= 80 and marks <= 100:
    print("Grade: A")
elif marks >= 70 and marks < 79:
    print("Grade: B")
elif marks >= 60 and marks < 69:
    print("Grade: C")
elif marks >= 40 and marks < 59:
    print("Grade: D")
else:
    print("Grade: F")