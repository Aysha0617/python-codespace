# Create a list
my_list = ['apple', 'banana', 'orange', 'apple', 'apple', 'banana']

# Create an empty dictionary to store the frequency of each element
frequency_dict = {}

# Iterate through the list
for item in my_list:
    # If the item is already in the dictionary, increment its count
    if item in frequency_dict:
        frequency_dict[item] += 1
    # If the item is not in the dictionary, add it with a count of 1
    else:
        frequency_dict[item] = 1

# Print the frequency of each element
print("Frequency of elements in the list:")
for key, value in frequency_dict.items():
    print(f"{key}: {value}")
