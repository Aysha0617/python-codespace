# Take input from the user for the string and the substring to find and replace
string = input("Enter a string: ")
find_substring = input("Enter the substring to find: ")
replace_substring = input("Enter the substring to replace with: ")

# Replace the substring using the replace() method
modified_string = string.replace(find_substring, replace_substring)

# Print the modified string
print(f"Modified string: {modified_string}")
