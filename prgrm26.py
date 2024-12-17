# Take input from the user
num = int(input("Enter a number: "))

# Store the original number to compare later
original_num = num

# Initialize a variable to store the reversed number
reversed_num = 0

# Reverse the number using a while loop
while num > 0:
    digit = num % 10  # Get the last digit
    reversed_num = reversed_num * 10 + digit  # Add the digit to the reversed number
    num = num // 10  # Remove the last digit from the original number

# Check if the original number is equal to the reversed number
if original_num == reversed_num:
    print(f"{original_num} is a palindrome.")
else:
    print(f"{original_num} is not a palindrome.")
