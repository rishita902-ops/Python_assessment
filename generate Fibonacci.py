# Python program to generate Fibonacci numbers up to N
# and store only even Fibonacci numbers in a list

# Function to generate Fibonacci series
def fibonacci(n):

    a = 0
    b = 1

    even_fibonacci = []

    print("\nFibonacci Series:")

    while a <= n:
        print(a, end=" ")

        # Store even Fibonacci numbers
        if a % 2 == 0:
            even_fibonacci.append(a)

        # Generate next Fibonacci number
        a, b = b, a + b

    return even_fibonacci


# Input from user
n = int(input("Enter the value of N: "))

# Function call
even_numbers = fibonacci(n)

# Display even Fibonacci numbers
print("\n\nEven Fibonacci Numbers:")
print(even_numbers)