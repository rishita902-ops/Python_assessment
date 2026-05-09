# Menu-Driven Mathematical Utility Program

def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact


def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


def is_armstrong(n):
    num_str = str(n)
    power = len(num_str)

    total = 0
    temp = n

    while temp > 0:
        digit = temp % 10
        total += digit ** power
        temp //= 10

    return total == n


# Main Program
while True:
    print("\n===== Mathematical Utility Menu =====")
    print("1. Find Factorial")
    print("2. Check Prime Number")
    print("3. Check Armstrong Number")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        num = int(input("Enter a number: "))

        if num < 0:
            print("Factorial does not exist for negative numbers.")
        else:
            print("Factorial of", num, "=", factorial(num))

    elif choice == 2:
        num = int(input("Enter a number: "))

        if is_prime(num):
            print(num, "is a Prime Number.")
        else:
            print(num, "is not a Prime Number.")

    elif choice == 3:
        num = int(input("Enter a number: "))

        if is_armstrong(num):
            print(num, "is an Armstrong Number.")
        else:
            print(num, "is not an Armstrong Number.")

    elif choice == 4:
        print("Exiting Program...")
        break

    else:
        print("Invalid choice! Please try again.")