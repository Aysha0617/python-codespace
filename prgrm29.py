# Take input from the user
num = int(input("Enter a number: "))

# Handle negative numbers by taking the absolute value
num = abs(num)

# Initialize variables for the largest and smallest digits
largest_digit = -1  # Initialize to a value lower than any digit
smallest_digit = 10  # Initialize to a value higher than any digit

# Loop through each digit of the number
while num > 0:
    digit = num % 10  # Get the last digit
    
    # Update the largest and smallest digits
    if digit > largest_digit:
        largest_digit = digit
    if digit < smallest_digit:
        smallest_digit = digit
    
    # Remove the last digit
    num = num // 10

# Print the largest and smallest digits
print(f"The largest digit is: {largest_digit}")
print(f"The smallest digit is: {smallest_digit}")
