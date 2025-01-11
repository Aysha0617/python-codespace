def count_occurrences(numbers, element):
    # Use the count() method to count occurrences of 'element' in the list
    count = numbers.count(element)
    return count

# Test the program
numbers = [23, 89, 12, 56, 45, 89, 78, 89, 34]
element = 89
count = count_occurrences(numbers, element)

print(f"The element {element} occurs {count} times in the list.")
