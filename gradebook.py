
"""gradebook.py: students, courses and the grade book saved as JSON."""

from __future__ import annotations

import json
import math
from pathlib import Path

GRADE_TABLE = [
    (90, 'A+', 'Outstanding'),
    (80, 'A', 'Excellent'),
    (70, 'B', 'Very good'),
    (60, 'C', 'Good'),
    (50, 'D', 'Fair'),
    (40, 'E', 'Pass'),
    (0, 'F', 'Not yet passed'),
]

MAX_MARK = 100


# TODO 1: Grade calculation
def grade_for(average: float) -> str:

    if isinstance(average, bool) or not isinstance(average, (int, float)):
        raise ValueError('Average must be a number from 0 to 100')

    if not math.isfinite(average) or average < 0 or average > MAX_MARK:
        raise ValueError('Average must be from 0 to 100')

    for lowest_mark, grade, description in GRADE_TABLE:
        if average >= lowest_mark:
            return grade

    return 'F'


# Student class
class Student:

    def __init__(self, roll_no: str, name: str):
        self.roll_no = roll_no
        self.name = name
        self.marks: dict[str, float] = {}

    def __repr__(self):
        return f'Student({self.roll_no!r}, {self.name!r})'


    # TODO 2: Add marks
    def add_mark(self, course_code: str, mark: float):

        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            raise ValueError('Mark must be a number from 0 to 100')

        if not math.isfinite(mark) or mark < 0 or mark > MAX_MARK:
            raise ValueError('Mark must be from 0 to 100')

        self.marks[course_code] = mark


    # TODO 3: Calculate average
    def average(self) -> float | None:

        if not self.marks:
            return None

        return round(sum(self.marks.values()) / len(self.marks), 2)


    def grade(self) -> str | None:

        avg = self.average()

        if avg is None:
            return None

        return grade_for(avg)


    # TODO 5: Convert student to dictionary
    def to_dict(self) -> dict:

        return {
            'roll_no': self.roll_no,
            'name': self.name,
            'marks': dict(self.marks)
        }


    @classmethod
    def from_dict(cls, data: dict):

        student = cls(data['roll_no'], data['name'])

        marks = data.get('marks', {})

        if not isinstance(marks, dict):
            raise ValueError('Student marks must be a dictionary')

        for course_code, mark in marks.items():
            student.add_mark(course_code, mark)

        return student


# Course class
class Course:

    def __init__(self, code: str, title: str):
        self.code = code
        self.title = title
        self.students: list[Student] = []

    def __repr__(self):
        return f'Course({self.code!r}, {self.title!r})'


    # TODO 4: Enrol students
    def enrol(self, student: Student):

        for enrolled in self.students:

            if enrolled.roll_no == student.roll_no:
                raise ValueError(
                    f'Student {student.roll_no} is already enrolled'
                )

        self.students.append(student)


    # Add marks to enrolled students
    def add_mark(self, roll_no: str, mark: float):

        for student in self.students:

            if student.roll_no == roll_no:
                student.add_mark(self.code, mark)
                return

        raise ValueError(
            f'Student {roll_no} is not enrolled in {self.code}'
        )


    # Calculate course average
    def average(self) -> float | None:

        marks = [
            student.marks[self.code]
            for student in self.students
            if self.code in student.marks
        ]

        if not marks:
            return None

        return round(sum(marks) / len(marks), 2)


    # TODO 5: Convert course to dictionary
    def to_dict(self) -> dict:

        return {
            'code': self.code,
            'title': self.title,
            'roll_nos': [
                student.roll_no for student in self.students
            ]
        }


# GradeBook class
class GradeBook:

    def __init__(self, name: str = 'Grade book'):
        self.name = name
        self.students: dict[str, Student] = {}
        self.courses: dict[str, Course] = {}


    def add_student(self, student: Student) -> Student:

        if student.roll_no in self.students:
            raise ValueError(
                f'There is already a student with roll number {student.roll_no}'
            )

        self.students[student.roll_no] = student

        return student


    def add_course(self, course: Course) -> Course:

        if course.code in self.courses:
            raise ValueError(
                f'There is already a course with code {course.code}'
            )

        self.courses[course.code] = course

        return course


    # Convert entire grade book to dictionary
    def to_dict(self) -> dict:

        return {
            'name': self.name,
            'students': [
                student.to_dict()
                for student in self.students.values()
            ],
            'courses': [
                course.to_dict()
                for course in self.courses.values()
            ]
        }


    # Create grade book from dictionary
    @classmethod
    def from_dict(cls, data: dict):

        book = cls(data.get('name', 'Grade book'))

        for item in data['students']:
            book.add_student(Student.from_dict(item))

        for item in data['courses']:

            course = book.add_course(
                Course(item['code'], item['title'])
            )

            for roll_no in item['roll_nos']:

                if roll_no not in book.students:
                    raise ValueError(
                        f'{item["code"]} lists {roll_no}, '
                        'who is not in the students list'
                    )

                course.enrol(book.students[roll_no])

        return book


    # Save grade book as JSON
    def save(self, path: Path):

        Path(path).write_text(
            json.dumps(self.to_dict(), indent=2) + '\n',
            encoding='utf-8'
        )


    # Load grade book from JSON
    @classmethod
    def load(cls, path: Path):

        return cls.from_dict(
            json.loads(
                Path(path).read_text(encoding='utf-8')
            )
        )
