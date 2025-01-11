def find_second_largest(numbers):
    # Remove duplicates by converting to a set, then back to a list
    unique_numbers = list(set(numbers))
    
    # Sort the list in descending order
    unique_numbers.sort(reverse=True)
    
    # Check if there are at least two unique elements
    if len(unique_numbers) >= 2:
        return unique_numbers[1]  # Second largest element
    else:
        return "There is no second largest element."

# Test the program
numbers = [23, 89, 12, 56, 45, 89, 78, 34]
second_largest = find_second_largest(numbers)

print(f"The second largest number in the list is: {second_largest}")
