def is_valid_identifier(identifier):
    # Check if the string is a valid Python identifier
    if identifier.isidentifier():
        return True
    return False

# Test cases
test_strings = [
    "valid_name",
    "invalid-name",
    "_valid123",
    "123invalid",
    "class",  # Reserved keyword
    "def",    # Reserved keyword
    "validName"
]

for test_str in test_strings:
    print(f"{test_str}: {is_valid_identifier(test_str)}")
