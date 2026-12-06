# main.py
# Student 1 starts this file. Student 2 and Student 3 add to it.

from student_profile import StudentProfile
from student_grades import StudentGrades

# ---------- Student 1: profile ----------
student = StudentProfile("Alvin Fernando", 14, "Male", "Ampayon, Butuan City",
                         "alvin.fernando@email.com", "Barium")
student.display()

# ---------- Student 2: grades ----------
grades = StudentGrades(student)
grades.add_grade("Mathematics", 1.25)
grades.add_grade("Chemistry", 1.50)
grades.add_grade("Physics", 1.75)
grades.add_grade("Biology", 1.25)
grades.add_grade("Computer Science", 1.00)
grades.display()