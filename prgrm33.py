# Take input from the user
string = input("Enter a string: ")

# Initialize counters for vowels and consonants
vowel_count = 0
consonant_count = 0

# Define the set of vowels
vowels = "aeiouAEIOU"

# Iterate through each character in the string
for char in string:
    if char.isalpha():  # Check if the character is an alphabet
        if char in vowels:
            vowel_count += 1
        else:
            consonant_count += 1

# Print the result
print(f"Vowels: {vowel_count}")
print(f"Consonants: {consonant_count}")
