# Take input from the user
string = input("Enter a string: ")

# Remove any spaces and convert the string to lowercase to make it case-insensitive
cleaned_string = string.replace(" ", "").lower()

# Check if the string is equal to its reverse
if cleaned_string == cleaned_string[::-1]:
    print(f"'{string}' is a palindrome.")
else:
    print(f"'{string}' is not a palindrome.")
