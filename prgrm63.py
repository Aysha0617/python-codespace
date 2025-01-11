# Create two dictionaries
dict1 = {
    "name": "Alice",
    "age": 25
}

dict2 = {
    "city": "New York",
    "email": "alice@example.com"
}

# Merge the dictionaries
merged_dict = {**dict1, **dict2}

# Print the merged dictionary
print("Merged Dictionary:")
print(merged_dict)
