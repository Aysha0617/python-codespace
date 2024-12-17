# Take input from the user
num = int(input("Enter a number: "))

# Initialize a variable to store the sum of digits
sum_of_digits = 0

# Handle negative numbers by taking the absolute value
num = abs(num)

# Calculate the sum of digits using a while loop
while num > 0:
    digit = num % 10  # Get the last digit
    sum_of_digits += digit  # Add the digit to the sum
    num = num // 10  # Remove the last digit from the number

# Print the sum of digits
print(f"The sum of the digits is: {sum_of_digits}")
