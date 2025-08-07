# Program to print grade based on marks

# Take marks as input from the user
marks = float(input("Enter your marks: "))

# Determine grade using elif
if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
else:
    print("Grade: F")
# Note: The grading scale can be adjusted based on specific requirements.