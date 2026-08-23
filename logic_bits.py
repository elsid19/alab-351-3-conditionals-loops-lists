"""
logic_bits.py (bonus / exploration)

Plays with Python's logical operators (and, or, not) on boolean input,
and with bitwise operators (& | ^ ~ << >>) on two small integers,
printing results in binary with bin() to show what happens at the bit
level.
"""

# --- Logical operators ---
a_input = input("Enter first boolean value (True/False or 1/0): ").strip().lower()
b_input = input("Enter second boolean value (True/False or 1/0): ").strip().lower()

a = a_input in ("true", "1")
b = b_input in ("true", "1")

print(f"\na = {a}, b = {b}")
print(f"a and b = {a and b}")
print(f"a or b  = {a or b}")
print(f"not a   = {not a}")
print(f"not b   = {not b}")

# --- Bitwise operators ---
x, y = 5, 3  # binary: 5 = 0b101, 3 = 0b011
print(f"\nx = {x} ({bin(x)}), y = {y} ({bin(y)})")
print(f"x & y  = {x & y}  ({bin(x & y)})   -> AND: bits set in both")
print(f"x | y  = {x | y}  ({bin(x | y)})   -> OR: bits set in either")
print(f"x ^ y  = {x ^ y}  ({bin(x ^ y)})   -> XOR: bits set in exactly one")
print(f"~x     = {~x}  ({bin(~x & 0xFF)} as 8-bit) -> NOT: flips every bit")
print(f"x << 1 = {x << 1}  ({bin(x << 1)}) -> shift left: multiply by 2")
print(f"x >> 1 = {x >> 1}  ({bin(x >> 1)}) -> shift right: divide by 2")
