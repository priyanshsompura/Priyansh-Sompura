# Student Performance Analyzer

A dependency-free Python command-line application for recording student marks
and analyzing academic performance.

## Run

Use Python 3.9 or newer:

```text
python student_performance.py
```

Enter comma-separated subject names, the number of students, and each student's
name and whole-number marks (0-100). The report shows each student's total,
average, grade, pass/fail result, and rank, followed by the class average, pass
rate, and top performer(s).

A student passes only when they score at least 35 in every subject. Grades are
based on the average: A+ (90-100), A (80-89), B (70-79), C (60-69), D (50-59),
E (35-49), and F (below 35).

## Tests

```text
python -m unittest
```
