def find_largest_number(numbers):
    # Use the max() function to find the largest number
    largest = max(numbers)
    return largest

# Test the program
numbers = [23, 89, 12, 56, 45, 78, 99, 34]
largest_number = find_largest_number(numbers)

print(f"The largest number in the list is: {largest_number}")
