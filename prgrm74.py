# Define the function to check if a number is prime
def is_prime(number):
    # Numbers less than 2 are not prime
    if number < 2:
        return False
    # Check for factors other than 1 and the number itself
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return
