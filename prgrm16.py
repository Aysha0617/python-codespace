# Take input from the user
char = input("Enter a character: ")

# Check the type of character
if char.isupper():
    print(f"The character '{char}' is an uppercase letter.")
elif char.islower():
    print(f"The character '{char}' is a lowercase letter.")
elif char.isdigit():
    print(f"The character '{char}' is a digit.")
else:
    print(f"The character '{char}' is a special character.")