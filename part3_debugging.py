"""Part 3: Debugging - fixed version of process_team_scores."""


def process_team_scores(scores_list):
    """
    Calculate the average score and return a list of passing scores (>= 50).
    Returns (average, passed_members). Average is None if there are no valid scores.
    """
    total_score = 0
    count = 0
    passed_members = []

    # Fix 1: iterate over ALL items (the original range(len - 1) skipped the last one)
    for score in scores_list:
        try:
            value = float(score)
        except (ValueError, TypeError):
            print(f"Skipping invalid value: {score!r}")
            continue

        total_score += value
        count += 1

        # Fix 2: >= 50 (the original used > 50, so a score of exactly 50 failed)
        if value >= 50:
            passed_members.append(score)

    # Fix 3: avoid ZeroDivisionError on an empty list (and divide by the valid count)
    try:
        average = total_score / count
    except ZeroDivisionError:
        average = None

    return average, passed_members


if __name__ == "__main__":
    tests = [
        [45, 50, 75, 90, 60],   # the original sample
        [],                     # empty list
        [50],                   # exactly 50
        [30, 20, 10],           # nobody passes
        [80, "Absent", 60],     # invalid value
    ]
    for t in tests:
        avg, passed = process_team_scores(t)
        print(f"Input: {t} -> Average: {avg}, Passed: {passed}")