# Take input from the user
print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

# Get the choice from the user
choice = input("Enter the number corresponding to the operation (1/2/3/4): ")

# Get the numbers to perform the operation
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Perform the operation based on the user's choice
if choice == '1':
    result = num1 + num2
    print(f"The result of {num1} + {num2} is {result}")
elif choice == '2':
    result = num1 - num2
    print(f"The result of {num1} - {num2} is {result}")
elif choice == '3':
    result = num1 * num2
    print(f"The result of {num1} * {num2} is {result}")
elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print(f"The result of {num1} / {num2} is {result}")
    else:
        print("Error! Division by zero is not allowed.")
else:
    print("Invalid input! Please select a valid operation (1/2/3/4).")
