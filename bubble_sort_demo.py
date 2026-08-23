"""
bubble_sort_demo.py

Implements bubble sort by hand (instead of using sorted()/.sort()) to
show how nested loops and index-based comparisons can sort a list.
Prints the list after every full pass of the outer loop so you can see
the sort happening step by step.
"""

numbers = [64, 25, 12, 22, 11]
print("Starting list:", numbers)

n = len(numbers)

# Outer loop: each pass "bubbles" the next-largest remaining value into
# its correct position at the end of the unsorted portion of the list.
for pass_num in range(n - 1):
    swapped = False

    # Inner loop: walk through adjacent pairs. The "- pass_num - 1" trims
    # off the end of the list because, after each pass, that many of the
    # largest values are already in their final sorted position.
    for i in range(n - pass_num - 1):
        if numbers[i] > numbers[i + 1]:
            # Swap the two elements because they're in the wrong order.
            numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
            swapped = True

    print(f"After pass {pass_num + 1}: {numbers}")

    # If we made it through a whole pass with no swaps, the list is
    # already sorted and we can stop early.
    if not swapped:
        break

print("Final sorted list:", numbers)
