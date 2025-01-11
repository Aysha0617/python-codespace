# Define the function to count vowels in a string
def count_vowels(string):
    vowels = "aeiouAEIOU"  # Include both lowercase and uppercase vowels
    count = 0
    for char in string:
        if char in vowels:
            count += 1
    return count

# Input string
input_string = "Hello, World!"

# Call the function to count the vowels
vowel_count = count_vowels(input_string)

# Print the result
print(f"The number of vowels in '{input_string}' is {vowel_count}")
