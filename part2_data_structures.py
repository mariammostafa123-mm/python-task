"""Part 2: Data Structures - dictionary + safe average calculation."""


def calculate_average_score(scores_dict):
    """
    Return the average of the numeric scores only (present students).
    Non-numeric values such as 'Absent' are skipped.
    Returns None if there are no valid scores.
    """
    total = 0
    count = 0

    for name, score in scores_dict.items():
        try:
            total += float(score)  # raises ValueError for 'Absent'
            count += 1
        except (ValueError, TypeError):
            print(f"Skipping {name}: '{score}' is not a valid score")

    if count == 0:
        return None  # no scores at all

    return total / count


students = {"Hana": 90, "Ahmed": 85, "Menna": "Absent", "Ali": 70}

average = calculate_average_score(students)
if average is None:
    print("No valid scores to calculate an average.")
else:
    print(f"Average score of present students: {average:.2f}")

# Extra tests
print(calculate_average_score({}))                          # None
print(calculate_average_score({"A": "Absent", "B": None}))  # None
print(calculate_average_score({"A": 50, "B": 100}))         # 75.0