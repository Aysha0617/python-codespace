def remove_duplicates(numbers):
    # Convert the list to a set to remove duplicates, then back to a list
    unique_numbers = list(set(numbers))
    return unique_numbers

# Test the program
numbers = [23, 89, 12, 56, 45, 89, 78, 89, 34]
unique_numbers = remove_duplicates(numbers)

print(f"List after removing duplicates: {unique_numbers}")
