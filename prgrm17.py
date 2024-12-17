# Take input from the user
marks = float(input("Enter the marks of the student: "))

# Calculate the grade based on the marks
if marks >= 90:
    grade = 'A+'
elif marks >= 80:
    grade = 'A'
elif marks >= 70:
    grade = 'B+'
elif marks >= 60:
    grade = 'B'
elif marks >= 50:
    grade = 'C+'
elif marks >= 40:
    grade = 'C'
else:
    grade = 'F'

# Output the grade
print(f"The grade of the student is: {grade}")