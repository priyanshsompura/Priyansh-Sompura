"""Collect student marks and report individual and class performance."""

from dataclasses import dataclass

PASS_MARK = 35
MAX_MARK = 100


@dataclass(frozen=True)
class StudentPerformance:
    name: str
    marks: dict[str, int]

    @property
    def total(self) -> int:
        return sum(self.marks.values())

    @property
    def average(self) -> float:
        return self.total / len(self.marks)

    @property
    def grade(self) -> str:
        return calculate_grade(self.average)

    @property
    def passed(self) -> bool:
        return all(mark >= PASS_MARK for mark in self.marks.values())


def calculate_grade(average: float) -> str:
    """Return a letter grade for an average mark from 0 to 100."""
    if not 0 <= average <= MAX_MARK:
        raise ValueError("Average must be between 0 and 100.")
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    if average >= PASS_MARK:
        return "E"
    return "F"


def create_student(name: str, marks: dict[str, int]) -> StudentPerformance:
    """Validate and create one student's performance record."""
    if not name.strip():
        raise ValueError("Student name cannot be empty.")
    if not marks:
        raise ValueError("At least one subject is required.")
    if any(not subject.strip() for subject in marks):
        raise ValueError("Subject names cannot be empty.")
    for subject, mark in marks.items():
        if isinstance(mark, bool) or not isinstance(mark, int):
            raise ValueError(f"Mark for {subject} must be a whole number.")
        if not 0 <= mark <= MAX_MARK:
            raise ValueError(f"Mark for {subject} must be between 0 and 100.")
    return StudentPerformance(name.strip(), dict(marks))


def prompt_subjects() -> list[str]:
    while True:
        subjects = [item.strip() for item in input(
            "Enter subject names separated by commas: "
        ).split(",")]
        if not all(subjects):
            print("Enter at least one non-empty subject name.")
        elif len({subject.casefold() for subject in subjects}) != len(subjects):
            print("Subject names must be unique.")
        else:
            return subjects


def prompt_positive_integer(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
        except ValueError:
            pass
        print("Enter a whole number greater than zero.")


def prompt_mark(student_name: str, subject: str) -> int:
    while True:
        try:
            mark = int(input(f"  {subject} mark for {student_name} (0-100): "))
            if 0 <= mark <= MAX_MARK:
                return mark
        except ValueError:
            pass
        print("Enter a whole-number mark from 0 to 100.")


def print_report(students: list[StudentPerformance]) -> None:
    ranked = sorted(students, key=lambda student: (-student.average, student.name.casefold()))
    print("\nSTUDENT PERFORMANCE")
    print(f"{'Rank':<6}{'Student':<24}{'Total':>8}{'Average':>10}{'Grade':>8}{'Result':>10}")
    print("-" * 66)

    previous_average = None
    rank = 0
    for position, student in enumerate(ranked, start=1):
        if student.average != previous_average:
            rank = position
            previous_average = student.average
        result = "PASS" if student.passed else "FAIL"
        print(
            f"{rank:<6}{student.name[:22]:<24}{student.total:>8}"
            f"{student.average:>10.2f}{student.grade:>8}{result:>10}"
        )

    class_average = sum(student.average for student in students) / len(students)
    pass_count = sum(student.passed for student in students)
    top_average = ranked[0].average
    top_students = [student.name for student in ranked if student.average == top_average]
    print("\nCLASS SUMMARY")
    print(f"Students: {len(students)}")
    print(f"Class average: {class_average:.2f}")
    print(f"Pass rate: {pass_count / len(students) * 100:.1f}%")
    print(f"Top performer(s): {', '.join(top_students)} ({top_average:.2f})")


def main() -> None:
    print("Student Marks and Academic Performance")
    subjects = prompt_subjects()
    student_count = prompt_positive_integer("Number of students: ")
    students = []

    for index in range(student_count):
        print(f"\nStudent {index + 1} of {student_count}")
        while True:
            name = input("Student name: ").strip()
            if name:
                break
            print("Student name cannot be empty.")
        marks = {
            subject: prompt_mark(name, subject)
            for subject in subjects
        }
        students.append(create_student(name, marks))

    print_report(students)


if __name__ == "__main__":
    main()
