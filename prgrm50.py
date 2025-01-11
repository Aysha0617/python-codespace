def rotate_list(numbers, N):
    # Handle case where N is larger than the list length
    N = N % len(numbers)
    
    # Rotate the list using slicing
    rotated_list = numbers[-N:] + numbers[:-N]
    
    return rotated_list

# Test the program
numbers = [23, 89, 12, 56, 45, 78, 99, 34]
N = 3  # Rotate by 3 positions
rotated_numbers = rotate_list(numbers, N)

print(f"Original list: {numbers}")
print(f"List after rotating by {N} positions: {rotated_numbers}")
