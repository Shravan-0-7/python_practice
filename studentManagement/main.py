import datetime
import threading
import time
import grade


class Student:
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.__marks=marks

        #Store admission date
        self.admissiondate=datetime.date.today()


    def display(self):
        print("ROLL NO: ",self.rollno)
        print("NAME: ",self.name)
        print("MARKS: ",self.__marks)
        print("GRADE: ",self.calculate_grade())
        print("Admission date: ",self.admissiondate)


    def get_marks(self):
        return self.__marks

    
    def set_marks(self,marks):
        if 0<=marks<=100:
            self.__marks=marks
        else:
            raise ValueError("Marks must be between 0 to 100")

    #Business logic
    def calculate_grade(self):
        return grade.calculate_grades(self.__marks)


#DEPARTMENT CONTAINER CLASS

class Department:
    def __init__(self,department_name):
        self.department_name=department_name
        self.students=[]

    def addStudents(self,student):
        self.students.append(student)

    def display_students(self):
        print("\n Department: ",self.department_name)
        for student in self.students:
            student.display()


def enter_marks():
    try:
        marks=int(input("Enter the marks: "))
        if marks<0 or marks>100:
            raise ValueError("Marks must be between 0 - 100")
        return marks
    except ValueError as e:
        print("Error",e)
        return None


#INHERITANCE
class MeritStudents(Student):
    def __init__(self,rollno,name,marks,scholarship):
        super().__init__(name,rollno,marks)
        self.scholarship=scholarship

    #method overloading
    def calculate_grade(self):
        if self.get_marks()>85:
            return "A+"
        else:
            return "A"

    def display(self):
        super().display()
        print("Scholarship: ",self.scholarship)


#MULTITHREADING
def generate_report():
    print("\n Report generation Started....")
    time.sleep(2)
    print("Student report generated successfully")


#MAIN PROGRAM

if __name__=="__main__":
    print("Student management system!")
    roll_no=int(input("Enter the roll No: "))
    name=input("Enter the name of the student: ")
    marks=enter_marks()
    if marks is not None:
        s1=Student(name,roll_no,marks)
        print("\n___Student Details___")
        s1.display()

        #Q3 getter and setter
        print("\n current marks: ",s1.get_marks())

        s1.set_marks(marks)
        print("updated marks: ",s1.get_marks())


        #Q5 department container
        department=Department("IT")
        department.addStudents(s1)

        s2=MeritStudents(102,"Aman",95,"5000")
        department.addStudents(s2)

        print("\n--- Department Student List ---")
        department.display_students()

        # Q8 - Module usage is through grade.py

        print("\nGrade module imported successfully!")

        t1=threading.Thread(target=generate_report)
        t1.start()
        t1.join()
        print("\nMain program completed.")




    

    
