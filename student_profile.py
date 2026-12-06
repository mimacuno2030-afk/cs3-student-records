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

    def display(self):
        print("===== STUDENT PROFILE =====")
        print(f"Name        : {self.name}")
        print(f"Age         : {self.age}")
        print(f"Sex         : {self.sex}")
        print(f"Address     : {self.address}")
        print(f"Email       : {self.email}")
        print(f"Grade Level : {self.grade_level}")
        print(f"Section     : {self.section}")
        print()

if __name__ == "__main__":
    test = StudentProfile("Marlon", 14, "Male", "Butuan City", "test@email.com", "Barium")
    test.display()