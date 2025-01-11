# Define the function to calculate GCD using Euclidean algorithm
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# Input two numbers
num1 = 56
num2 = 98

# Call the function to calculate the GCD
result = gcd(num1, num2)

# Print the result
print(f"The GCD of {num1} and {num2} is {result}")
