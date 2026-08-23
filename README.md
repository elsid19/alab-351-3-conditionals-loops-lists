# Lab 3: Conditionals, Loops, and Lists

## Files

- `grade_checker.py` — numeric grade to letter grade converter (if/elif/else)
- `even_sum.py` — sum of even numbers 1-50, using both `for` and `while` loops
- `list_operations.py` — list creation, sorting, append, remove, reverse
- `bubble_sort_demo.py` — manual bubble sort implementation with per-pass output
- `logic_bits.py` — (bonus) logical and bitwise operator demonstrations

## Sample Output

### grade_checker.py
```
Enter a numeric grade (0-100): 92
Your grade is: A
Congratulations, you passed!
```
Boundary values tested: 100->A, 90->A, 89->B, 80->B, 70->C, 60->D, 59->F, 0->F, all map correctly.

### even_sum.py
```
The sum of even numbers from 1 to 50 is 650.
The sum of even numbers from 1 to 50 is 650.
Both loop versions produce the same result.
```
The `for` loop is slightly clearer here since `range(1, 51)` handles the
iteration bounds automatically, whereas the `while` loop needs a manual
counter that must be incremented correctly to avoid an infinite loop.

### list_operations.py
```
Original list: [42, 7, 19, 3, 56, 23]
Sorted list (using sorted(), original unchanged): [3, 7, 19, 23, 42, 56]
Original list is still: [42, 7, 19, 3, 56, 23]
Sorted list (using .sort(), in place): [3, 7, 19, 23, 42, 56]
List after appending 99: [3, 7, 19, 23, 42, 56, 99]
List after removing the value 3: [7, 19, 23, 42, 56, 99]
Reversed list: [99, 56, 42, 23, 19, 7]
```

### bubble_sort_demo.py
```
Starting list: [64, 25, 12, 22, 11]
After pass 1: [25, 12, 22, 11, 64]
After pass 2: [12, 22, 11, 25, 64]
After pass 3: [12, 11, 22, 25, 64]
After pass 4: [11, 12, 22, 25, 64]
Final sorted list: [11, 12, 22, 25, 64]
```

### logic_bits.py (bonus)
```
Enter first boolean value (True/False or 1/0): True
Enter second boolean value (True/False or 1/0): False

a = True, b = False
a and b = False
a or b  = True
not a   = False
not b   = True

x = 5 (0b101), y = 3 (0b11)
x & y  = 1  (0b1)   -> AND: bits set in both
x | y  = 7  (0b111)   -> OR: bits set in either
x ^ y  = 6  (0b110)   -> XOR: bits set in exactly one
~x     = -6  (0b11111010 as 8-bit) -> NOT: flips every bit
x << 1 = 10  (0b1010) -> shift left: multiply by 2
x >> 1 = 2  (0b10) -> shift right: divide by 2
```
