class Student:
    def __init__(self, name, student_class, rollno, address, bloodgrp):
        print("This is student details")
        self.name = name
        self.student_class = student_class
        self.rollno = rollno
        self.address = address
        self.bloodgrp = bloodgrp

    def tamil(self, m1):
        return "The Tamil mark is:", m1

    def eng(self, m2):
        return "The English mark is:", m2

    def math(self, m3):
        return "The Math mark is:", m3


# object creation
student1 = Student("Divya", "12th", 101, "Minjur", "O+")

# display student details
print(student1.name, student1.student_class,
      student1.rollno, student1.address, student1.bloodgrp)

# display marks
print(student1.tamil(100))
print(student1.eng(100))
print(student1.math(34))
