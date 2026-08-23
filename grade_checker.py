"""
grade_checker.py

Asks the user for a numeric grade (0-100) and converts it to a letter
grade using an if/elif/else structure, then prints an encouraging or
congratulatory message depending on the result.
"""

def get_letter_grade(score):
    # Boundaries are checked from highest to lowest so that edge values
    # like 100, 90, 60, and 0 fall into the correct bucket. Using >=
    # for each threshold means 90 lands in "A" and 89 falls through to "B".
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def main():
    grade = float(input("Enter a numeric grade (0-100): "))

    letter = get_letter_grade(grade)
    print(f"Your grade is: {letter}")

    # A-C is passing, D-F means the student should try again.
    if letter in ("A", "B", "C"):
        print("Congratulations, you passed!")
    else:
        print("Don't give up, you can improve next time!")


if __name__ == "__main__":
    main()
