def divide_numbers(a: float, b: float) -> float:
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
        return None
    except TypeError:
        print("Error: Invalid input type. Please provide numbers.")
        return None
    else:
        print("Division successful!")
        return result
    finally:
        print("Execution of divide_numbers completed.")

# Test cases
print(divide_numbers(10, 2)) # Valid division
print(divide_numbers(10, 0)) # ZeroDivisionError
print(divide_numbers(10, 'a')) # TypeError


def exception_handling_demo():
    try:
        a = int(input("Enter a number: "))
        b = int(input("Enter another number: "))
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except ValueError:
        print("Error: Invalid input. Please enter numeric values.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    else:
        print(f"Result: {result}")
    finally:
        print("Execution completed.")

exception_handling_demo()