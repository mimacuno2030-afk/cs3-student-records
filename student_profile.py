# student_profile.py
# Owner: Student 1


class StudentProfile:
    """One Grade 9 student's personal information."""

    def __init__(self, name, age, sex, address, email, section, grade_level="Grade 9"):
        self.name = name
        self.age = age
        self.sex = sex
        self.address = address
        self.email = email
        self.section = section
        self.grade_level = grade_level
        