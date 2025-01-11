def find_smallest_number(numbers):
    # Use the min() function to find the smallest number
    smallest = min(numbers)
    return smallest

# Test the program
numbers = [23, 89, 12, 56, 45, 78, 99, 34]
smallest_number = find_smallest_number(numbers)

print(f"The smallest number in the list is: {smallest_number}")
