def calculate_grade(scores):
    """Calculate average and letter grade from a list of scores."""
    if not isinstance(scores, list):
        raise TypeError("Input must be a list")
    if len(scores) == 0:
        return {}

    average = sum(scores) / len(scores)

    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"

    return {
        "average": average,
        "grade": grade
    }

print(calculate_grade([100, 100, 100]))  # {'average': 100.0, 'grade': 'A'}
print(calculate_grade([95, 87, 92, 88]))  # {'average': 90.5, 'grade': 'A'}
print(calculate_grade([85, 80, 82]))      # {'average': 82.33333333333333, 'grade': 'B'}
print(calculate_grade([75, 80, 78]))      # {'average': 77.66666666666667, 'grade': 'C'}
print(calculate_grade([60, 65, 62]))      # {'average': 62.333333333333336, 'grade': 'D'}
print(calculate_grade([50, 55, 58]))      # {'average': 54.333333333333336, 'grade': 'F'}