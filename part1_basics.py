"""Part 1: The Basics - grades list, get_grade function, and a loop."""


def get_grade(score):
    """Return the grade label for a numeric score."""
    if score >= 85:
        return "ممتاز"
    elif score >= 65:
        return "جيد"
    elif score >= 50:
        return "مقبول"
    else:
        return "راسب"


scores = [92, 78, 55, 40, 85]

for score in scores:
    print(f"Score: {score} -> Grade: {get_grade(score)}")