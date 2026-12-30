
"""test_gradebook.py: unit tests for the student grade book."""

import json
import tempfile
import unittest
from pathlib import Path

from gradebook import Course, GradeBook, Student, grade_for


class GradeTests(unittest.TestCase):

    # Original example test 1
    def test_90_is_a_plus(self):
        self.assertEqual(grade_for(90), 'A+')

    # Original example test 2
    def test_average_of_three(self):
        student = Student('R01', 'Test Student')

        for code, mark in [('DS', 80), ('DB', 90), ('OS', 85)]:
            student.add_mark(code, mark)

        self.assertEqual(student.average(), 85.0)

    # TODO 6: Our additional tests

    # Test 3: Grade boundaries
    def test_grade_boundaries(self):
        self.assertEqual(grade_for(80), 'A')
        self.assertEqual(grade_for(70), 'B')
        self.assertEqual(grade_for(60), 'C')
        self.assertEqual(grade_for(50), 'D')
        self.assertEqual(grade_for(40), 'E')
        self.assertEqual(grade_for(39.99), 'F')

    # Test 4: Invalid averages
    def test_invalid_average_raises_error(self):
        with self.assertRaises(ValueError):
            grade_for(-1)

        with self.assertRaises(ValueError):
            grade_for(101)

    # Test 5: Adding a mark and replacing an earlier mark
    def test_add_mark_and_replace(self):
        student = Student('R02', 'Test Student')

        student.add_mark('PY', 75)
        student.add_mark('PY', 90)

        self.assertEqual(student.marks['PY'], 90)

    # Test 6: Invalid marks are rejected
    def test_invalid_marks_raise_error(self):
        student = Student('R03', 'Test Student')
        student.add_mark('PY', 80)

        invalid_marks = [101, -5, 'abc', True, False]

        for mark in invalid_marks:
            with self.assertRaises(ValueError):
                student.add_mark('PY', mark)

        # Original valid mark should remain unchanged
        self.assertEqual(student.marks['PY'], 80)

    # Test 7: Student without marks
    def test_student_without_marks(self):
        student = Student('R04', 'Test Student')

        self.assertIsNone(student.average())
        self.assertIsNone(student.grade())

    # Test 8: Course enrolment and course average
    def test_course_enrolment_and_average(self):
        student1 = Student('R05', 'Student One')
        student2 = Student('R06', 'Student Two')

        course = Course('PY', 'Python Programming')

        course.enrol(student1)
        course.enrol(student2)

        course.add_mark('R05', 80)
        course.add_mark('R06', 90)

        self.assertEqual(course.average(), 85.0)

        with self.assertRaises(ValueError):
            course.enrol(student1)

    # Test 9: Saving and loading a grade book
    def test_save_and_load_gradebook(self):
        book = GradeBook('Test Grade Book')

        student = Student('R07', 'Test Student')
        student.add_mark('PY', 95)

        book.add_student(student)

        course = Course('PY', 'Python Programming')
        book.add_course(course)
        course.enrol(student)

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / 'gradebook.json'

            book.save(file_path)
            loaded_book = GradeBook.load(file_path)

            self.assertEqual(loaded_book.name, 'Test Grade Book')
            self.assertEqual(
                loaded_book.students['R07'].marks['PY'], 95
            )
            self.assertEqual(
                loaded_book.students['R07'].grade(), 'A+'
            )

    # Test 10: Invalid mark in JSON file
    def test_invalid_mark_in_json_raises_error(self):
        bad_data = {
            'name': 'Invalid Grade Book',
            'students': [
                {
                    'roll_no': 'R08',
                    'name': 'Test Student',
                    'marks': {'PY': 101}
                }
            ],
            'courses': []
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / 'bad_gradebook.json'

            file_path.write_text(
                json.dumps(bad_data),
                encoding='utf-8'
            )

            with self.assertRaises(ValueError):
                GradeBook.load(file_path)


if __name__ == '__main__':
    unittest.main()
