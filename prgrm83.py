import numpy as np

# Generate a 1D array of 10 random numbers
random_numbers = np.random.randint(1, 100, size=10)

# Calculate the mean, median, and standard deviation
mean = np.mean(random_numbers)
median = np.median(random_numbers)
std_deviation = np.std(random_numbers)

# Print the results
print("Generated random numbers:", random_numbers)
print("Mean:", mean)
print("Median:", median)
print("Standard Deviation:", std_deviation)
