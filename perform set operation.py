# Python program to perform set operations

# Input sets from user
set1 = set(map(int, input("Enter elements of Set 1: ").split()))
set2 = set(map(int, input("Enter elements of Set 2: ").split()))

# Union
union_set = set1.union(set2)

# Intersection
intersection_set = set1.intersection(set2)

# Symmetric Difference
symmetric_diff = set1.symmetric_difference(set2)

# Subset check
is_subset1 = set1.issubset(set2)
is_subset2 = set2.issubset(set1)

# Display results
print("\nUnion of Sets:")
print(union_set)

print("\nIntersection of Sets:")
print(intersection_set)

print("\nSymmetric Difference of Sets:")
print(symmetric_diff)

print("\nSubset Operations:")

if is_subset1:
    print("Set 1 is a subset of Set 2")
else:
    print("Set 1 is not a subset of Set 2")

if is_subset2:
    print("Set 2 is a subset of Set 1")
else:
    print("Set 2 is not a subset of Set 1")