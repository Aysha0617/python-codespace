# Take input from the user for the number
num = int(input("Enter a number: "))

# Print the multiplication table for the given number
print(f"Multiplication table of {num}:")
for i in range(1, 11):  # Loop from 1 to 10
    print(f"{num} x {i} = {num * i}")
