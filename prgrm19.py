# Take input for the three sides of the triangle
a = float(input("Enter the first side of the triangle: "))
b = float(input("Enter the second side of the triangle: "))
c = float(input("Enter the third side of the triangle: "))

# Check if the sides form a valid triangle using the triangle inequality theorem
if a + b > c and a + c > b and b + c > a:
    # Determine the type of the triangle based on the sides
    if a == b == c:
        print("The triangle is equilateral.")
    elif a == b or b == c or a == c:
        print("The triangle is isosceles.")
    else:
        print("The triangle is scalene.")
else:
    print("The sides do not form a valid triangle.")