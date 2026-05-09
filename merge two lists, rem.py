# Python program to merge two lists, remove duplicates,
# sort in descending order, and display numbers
# divisible by both 3 and 5

# Input two lists from user
list1 = list(map(int, input("Enter elements of first list: ").split()))
list2 = list(map(int, input("Enter elements of second list: ").split()))

# Merge lists
merged_list = list1 + list2

# Remove duplicates
unique_list = []

for num in merged_list:
    if num not in unique_list:
        unique_list.append(num)

# Sort list in descending order
unique_list.sort(reverse=True)

# Find numbers divisible by both 3 and 5
result = []

for num in unique_list:
    if num % 3 == 0 and num % 5 == 0:
        result.append(num)

# Display results
print("\nMerged List without Duplicates:")
print(unique_list)

print("\nNumbers divisible by both 3 and 5:")
print(result)