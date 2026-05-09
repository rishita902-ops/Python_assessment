# Function for division with exception handling

def divide_numbers(a, b):
    try:
        result = a / b
        print("Result =", result)

    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")

    except ValueError:
        print("Error: Please enter valid numeric values.")

    except Exception as e:
        print("Unexpected Error:", e)


# Taking user input
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    divide_numbers(num1, num2)

except ValueError:
    print("Invalid input! Please enter numbers only.")