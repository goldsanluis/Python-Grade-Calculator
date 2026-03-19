# Grade Calculator

A Python function that takes a list of scores, computes the average,
and returns the equivalent letter grade (A–F).

## What It Does
- Calculates the average of all scores in the list
- Assigns a letter grade based on the average:
  - A: 90 and above
  - B: 80–89
  - C: 70–79
  - D: 60–69
  - F: below 60
- Returns an empty dict for empty input
- Raises a TypeError if input is not a list

## Sample Output
calculate_grade([95, 87, 92, 88])  # {'average': 90.5, 'grade': 'A'}
calculate_grade([75, 80, 78])      # {'average': 77.67, 'grade': 'C'}
calculate_grade([50, 55, 58])      # {'average': 54.33, 'grade': 'F'}

## Requirements
- Python 3.x

## Author
Ghani Regina Gold B. San Luis
