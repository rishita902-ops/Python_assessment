# Python calculator program using multiple exception blocks

try:
    # Input numbers
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Input operation
    print("\nChoose Operation")
    print("+ for Addition")
    print("- for Subtraction")
    print("* for Multiplication")
    print("/ for Division")

    operator = input("Enter operator: ")

    # Perform calculation
    if operator == "+":
        result = num1 + num2

    elif operator == "-":
        result = num1 - num2

    elif operator == "*":
        result = num1 * num2

    elif operator == "/":
        result = num1 / num2

    else:
        raise ValueError("Invalid operator entered.")

    # Display result
    print("\nResult =", result)

# Exception for division by zero
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

# Exception for invalid numeric input
except ValueError as e:
    print("Error:", e)

# General exception block
except Exception as e:
    print("Unexpected Error:", e)

# Finally block
finally:
    print("Calculator program ended.")