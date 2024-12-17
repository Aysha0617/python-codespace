# Take input from the user
num = int(input("Enter a number: "))

# Initialize a variable to count the digits
digit_count = 0

# Handle negative numbers by taking the absolute value
num = abs(num)

# Count the digits using a while loop
while num > 0:
    digit_count += 1
    num = num // 10  # Remove the last digit from the number

# If the number is 0, it has 1 digit
if digit_count == 0:
    digit_count = 1

# Print the count of digits
print(f"The number has {digit_count} digits.")
