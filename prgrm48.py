def check_element_exists(numbers, element):
    # Check if the element exists in the list using 'in' operator
    if element in numbers:
        return True
    else:
        return False

# Test the program
numbers = [23, 89, 12, 56, 45, 78, 99, 34]
element = 56
exists = check_element_exists(numbers, element)

if exists:
    print(f"The element {element} exists in the list.")
else:
    print(f"The element {element} does not exist in the list.")
