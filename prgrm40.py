def join_strings(string_list):
    # Use the join() method to join the list of strings into a single string
    result = ' '.join(string_list)
    return result

# Test the program
string_list = ["This", "is", "a", "sample", "string."]
result_string = join_strings(string_list)

print(f"Joined string: {result_string}")
