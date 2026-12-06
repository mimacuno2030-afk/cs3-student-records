
# student_grades.py
# Owner: Student 2

from student_profile import StudentProfile

SUBJECTS = [
    "Mathematics",
    "Chemistry",
    "Physics",
    "Biology",
    "Computer Science"
]

VALID_GRADES = [
    1.00, 1.25, 1.50, 1.75, 2.00,
    2.25, 2.50, 2.75, 3.00
]


class StudentGrades:
    """The grades of one student in five subjects."""

    def __init__(self, student):
        self.student = student
        self.grades = {}

    def add_grade(self, subject, grade):
        if subject not in SUBJECTS:
            print("Unknown subject:", subject)
            return

        if grade not in VALID_GRADES:
            print(f"Invalid grade for {subject}: {grade}")
            return

        self.grades[subject] = grade
