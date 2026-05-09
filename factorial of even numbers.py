def even_factorials(numbers):
    def factorial(n):
        fact = 1
        for i in range(1, n + 1):
            fact *= i
        return fact

    result = []

    for num in numbers:
        if num % 2 == 0:   # Check if number is even
            result.append(factorial(num))

    return result


# Example usage
nums = [1, 2, 3, 4, 5, 6]
print(even_factorials(nums))