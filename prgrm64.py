# Create a dictionary
my_dict = {
    "a": 10,
    "b": 20,
    "c": 30,
    "d": 40
}

# Find the key with the maximum value
max_key = max(my_dict, key=my_dict.get)

# Print the key with the maximum value
print("Key with the maximum value:", max_key)
print("Maximum value:", my_dict[max_key])
