# Define the recursive function to calculate Fibonacci numbers
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# Number of terms in the Fibonacci sequence to generate
terms = 10

# Print the Fibonacci sequence
print(f"Fibonacci sequence up to {terms} terms:")
for i in range(terms):
    print(fibonacci(i), end=" ")
