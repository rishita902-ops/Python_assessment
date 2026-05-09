# Python program to generate first N prime numbers
# and calculate their sum and average

n = int(input("Enter the value of N: "))

prime_numbers = []
num = 2

# Generate prime numbers
while len(prime_numbers) < n:
    is_prime = True

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        prime_numbers.append(num)

    num += 1

# Calculate sum and average
total = sum(prime_numbers)
average = total / n

# Display results
print("\nFirst", n, "Prime Numbers:")
for prime in prime_numbers:
    print(prime, end=" ")

print("\n\nSum of Prime Numbers =", total)
print("Average of Prime Numbers =", average)