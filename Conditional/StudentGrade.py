# Result card of a Student
marks = int(input("Enter the marks : "))

# if marks are between 81 and 100
if marks > 80:
    print("Very Good")

# if marks are between 61 and 80
elif marks > 60:
    print("Good")

# if marks are between 41 and 60
elif marks > 40:
    print("Average")

# if marks are below 40
else:
    print("Fail")