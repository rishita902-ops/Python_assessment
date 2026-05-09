# Program to check Armstrong numbers

n = int(input("Enter a number: "))

temp = n
sum = 0

# Count number of digits
digits = len(str(n))

# Calculate sum of digits raised to the power of digits
while temp > 0:
    digit = temp % 10
    sum = sum + (digit ** digits)
    temp = temp // 10

# Check Armstrong condition
if sum == n:
    print(n, "is an Armstrong number")
else:
    print(n, "is not an Armstrong number")