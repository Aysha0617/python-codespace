def calculate_average(numbers):
    if numbers:  # Check if the list is not empty
        total_sum = sum(numbers)
        count = len(numbers)
        average = total_sum / count
        return average
    else:
        return "The list is empty"

# Test the program
numbers = [23, 89, 12, 56, 45, 78, 99, 34]
average = calculate_average(numbers)

print(f"The average of the numbers in the list is: {average}")
