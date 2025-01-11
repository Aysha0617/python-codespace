# Define the function to calculate the factorial of a number
def factorial(number):
    if number == 0 or number == 1:
        return 1
    else:
        result = 1
        for i in range(2, number + 1):
            result *= i
        return result

# Call the function with a number
num = 5
result = factorial(num)

# Print the result
print(f"The factorial of {num} is {result}")
