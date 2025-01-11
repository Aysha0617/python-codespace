# Create a dictionary
my_dict = {
    "banana": 3,
    "apple": 4,
    "cherry": 2,
    "date": 5
}

# Sort the dictionary by values
sorted_dict = dict(sorted(my_dict.items(), key=lambda item: item[1]))

# Print the sorted dictionary
print("Dictionary sorted by values:")
print(sorted_dict)
