"""
list_operations.py

Demonstrates creating a list and running through the common list
operations: printing, sorting (both non-destructively and in place),
appending, removing, and reversing.
"""

# Step 1: Create a list of at least 5 integers.
numbers = [42, 7, 19, 3, 56, 23]
print("Original list:", numbers)

# Step 2: sorted() returns a NEW sorted list without touching the original.
sorted_copy = sorted(numbers)
print("Sorted list (using sorted(), original unchanged):", sorted_copy)
print("Original list is still:", numbers)

# Step 3: .sort() sorts the list in place (modifies `numbers` itself).
numbers.sort()
print("Sorted list (using .sort(), in place):", numbers)

# Step 4: Append a new integer to the end of the list.
numbers.append(99)
print("List after appending 99:", numbers)

# Step 5: Remove an element (by value here).
numbers.remove(3)
print("List after removing the value 3:", numbers)

# Step 6: Reverse the list in place.
numbers.reverse()
print("Reversed list:", numbers)
