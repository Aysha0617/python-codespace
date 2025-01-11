# Create a tuple
my_tuple = (10, 20, 30, 40, 50)

# Element to find the index of
element = 30

# Find the index of the element
if element in my_tuple:
    index = my_tuple.index(element)
    print(f"The index of {element} in the tuple is: {index}")
else:
    print(f"{element} is not in the tuple")
