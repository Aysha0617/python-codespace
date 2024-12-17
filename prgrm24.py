# Take input from the user
num = int(input("Enter a number: "))

# Initialize the factorial to 1 (as factorial of 0 is 1)
factorial = 1

# Calculate the factorial using a for loop
if num < 0:
    print("Factorial does not exist for negative numbers.")
elif num == 0:
    print("The factorial of 0 is 1.")
else:
    for i in range(1, num + 1):
        factorial *= i  # Multiply factorial by i at each step
    print(f"The factorial of {num} is {factorial}.")
