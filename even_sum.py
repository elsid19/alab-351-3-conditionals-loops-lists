"""
even_sum.py

Calculates the sum of all even numbers from 1 to 50 using both a
for-loop and a while-loop, then compares the two results.
"""

# --- Version 1: for loop ---
for_sum = 0
for number in range(1, 51):
    if number % 2 == 0:
        for_sum += number

print(f"The sum of even numbers from 1 to 50 is {for_sum}.")

# --- Version 2: while loop ---
# Same task, but using a while loop with a manual counter instead of
# range() driving the iteration.
while_sum = 0
counter = 1
while counter <= 50:
    if counter % 2 == 0:
        while_sum += counter
    counter += 1

print(f"The sum of even numbers from 1 to 50 is {while_sum}.")

# Comment/verification: both loops walk through the same 1-50 range and
# add up the same even numbers, so they produce the same result (650).
if for_sum == while_sum:
    print("Both loop versions produce the same result.")
else:
    print("The loop versions disagree - check the logic!")

# Which is clearer? The for-loop is a bit more concise here because
# range(1, 51) handles the start/stop/step for us. The while-loop needs
# an explicit counter variable that we must remember to increment, which
# is an extra place to introduce a bug (e.g. forgetting counter += 1
# would create an infinite loop). For a fixed, known range like this,
# the for-loop is the clearer choice.
