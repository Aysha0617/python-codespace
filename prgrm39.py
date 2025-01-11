def count_words(input_string):
    # Split the string into words using whitespace as the delimiter
    words = input_string.split()
    
    # Count the number of words
    word_count = len(words)
    
    return word_count, words

# Test the program
input_string = "This is a sample string with several words."
word_count, words = count_words(input_string)

print(f"Words: {words}")
print(f"Word count: {word_count}")
