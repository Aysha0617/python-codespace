# Take input from the user
char = input("Enter a character: ").lower()

# Check if the character is a vowel or consonant
if char in 'aeiou':
    print(f"The character '{char}' is a vowel.")
elif char.isalpha():  # Check if it's a letter
    print(f"The character '{char}' is a consonant.")
else:
    print("Please enter a valid alphabetic character.")