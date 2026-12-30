class Student:
    def __init__(self,name,abb_Class,rollno,address,bloodgrp):
        print("this is a student detials")
        self.name=name
        self.abb_Class=Class
        self.rollno=rollno
        self.address=address
        self.bloodgrp=bloodgrp
    
    def __del__(self):
        print("the student details was closed",self.name)
    
    def tamil(self,m1):
        return("the tamil mark is :",m1)
    def eng(self,m2):
        return("the eng mark is :",m2)
    def math(self,m3):
        return("the math mark is:",m3)
    



    student1 = Student("divya","12th",101,"minjur","o+")
    print( student1.name, student1.abb_Class, student1.rollno, student1.address, student1.bloodgrp)
    print(student1. tamil(100))
    print(student1. eng(100))
    print(student1. math(34))
