import unittest

from student_performance import calculate_grade, create_student


class StudentPerformanceTests(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual(calculate_grade(90), "A+")
        self.assertEqual(calculate_grade(80), "A")
        self.assertEqual(calculate_grade(70), "B")
        self.assertEqual(calculate_grade(60), "C")
        self.assertEqual(calculate_grade(50), "D")
        self.assertEqual(calculate_grade(35), "E")
        self.assertEqual(calculate_grade(34.99), "F")

    def test_student_totals_average_and_result(self):
        student = create_student("  Sam  ", {"Math": 80, "Science": 90})

        self.assertEqual(student.name, "Sam")
        self.assertEqual(student.total, 170)
        self.assertEqual(student.average, 85)
        self.assertEqual(student.grade, "A")
        self.assertTrue(student.passed)

    def test_failing_one_subject_fails_student(self):
        student = create_student("Lee", {"Math": 100, "Science": 34})

        self.assertFalse(student.passed)
        self.assertEqual(student.grade, "C")

    def test_rejects_invalid_marks_and_missing_subjects(self):
        for mark in (-1, 101, 75.5, True):
            with self.subTest(mark=mark):
                with self.assertRaises(ValueError):
                    create_student("Alex", {"Math": mark})
        with self.assertRaises(ValueError):
            create_student("Alex", {})

    def test_rejects_invalid_average(self):
        for average in (-1, 101):
            with self.subTest(average=average):
                with self.assertRaises(ValueError):
                    calculate_grade(average)


if __name__ == "__main__":
    unittest.main()
