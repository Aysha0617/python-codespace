# Take input from the user
string = input("Enter a string: ")

# Create an empty dictionary to store the frequency of each character
char_frequency = {}

# Iterate through each character in the string
for char in string:
    # If the character is already in the dictionary, increment its count
    if char in char_frequency:
        char_frequency[char] += 1
    else:
        # If the character is not in the dictionary, add it with count 1
        char_frequency[char] = 1

# Print the frequency of each character
print("Character frequency:")
for char, freq in char_frequency.items():
    print(f"'{char}': {freq}")
