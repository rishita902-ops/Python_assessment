# Python function to find second largest and second smallest
# without using built-in sorting functions

def find_second_elements(numbers):

    # Remove duplicate values
    unique_numbers = []

    for num in numbers:
        if num not in unique_numbers:
            unique_numbers.append(num)

    # Check if list has at least two unique elements
    if len(unique_numbers) < 2:
        return "List must contain at least two different numbers."

    # Initialize values
    smallest = second_smallest = float('inf')
    largest = second_largest = float('-inf')

    # Find smallest and largest elements
    for num in unique_numbers:

        # For smallest and second smallest
        if num < smallest:
            second_smallest = smallest
            smallest = num

        elif num < second_smallest:
            second_smallest = num

        # For largest and second largest
        if num > largest:
            second_largest = largest
            largest = num

        elif num > second_largest:
            second_largest = num

    return second_smallest, second_largest


# Input from user
numbers = list(map(int, input("Enter integers separated by space: ").split()))

result = find_second_elements(numbers)

# Display result
if type(result) == tuple:
    print("Second Smallest Element =", result[0])
    print("Second Largest Element =", result[1])
else:
    print(result)