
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

    def get_average(self):
        if len(self.grades) == 0:
            return 0

        return round(
            sum(self.grades.values()) / len(self.grades), 2
        )

    def get_remark(self):
        if self.get_average() <= 1.50 and self.get_average() > 0:
            return "With Honors"
        else:
            return "Passed"

    def display(self):
        print(f"===== GRADES: {self.student.name} =====")

        for subject in SUBJECTS:
            if subject in self.grades:
                print(f"{subject:<16} : {self.grades[subject]:.2f}")

        print(f"{'Average':<16} : {self.get_average():.2f}")
        print(f"{'Remark':<16} : {self.get_remark()}")
        print()


if __name__ == "__main__":
    test_student = StudentProfile(
        "Test Student",
        14,
        "Female",
        "Libertad, Butuan City",
        "test@email.com",
        "Lithium"
    )

    test = StudentGrades(test_student)

    test.add_grade("Mathematics", 2.00)
    test.add_grade("Physics", 2.50)
    test.add_grade("History", 1.00)
    test.add_grade("Biology", 3.50)

    test.display()
