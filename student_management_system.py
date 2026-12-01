
class Student:
    def __init__(self, name, student_id, email, age, department, marks=0):
        self.name = name
        self.student_id = student_id
        self.__email = email  # Encapsulation
        self.age = age
        self.department = department
        self.__marks = marks

    def display_info(self):
        print("\n--- Student Information ---")
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Email:", self.__email)
        print("Age:", self.age)
        print("Department:", self.department)

    # Method Overloading using *args
    def calculate_result(self, *marks):
        if marks:
            average = sum(marks) / len(marks)
        else:
            average = self.__marks

        print("Average Marks:", average)

        if average >= 80:
            print("Grade: A+")
        elif average >= 70:
            print("Grade: A")
        elif average >= 60:
            print("Grade: B")
        elif average >= 50:
            print("Grade: C")
        else:
            print("Grade: F")

    def get_student_type(self):
        return "General Student"


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester, marks=0):
        super().__init__(name, student_id, email, age, department, marks)
        self.semester = semester

    def display_info(self):
        super().display_info()
        print("Semester:", self.semester)

    # Method Overriding
    def get_student_type(self):
        return "Undergraduate Student"


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic, marks=0):
        super().__init__(name, student_id, email, age, department, marks)
        self.research_topic = research_topic

    def display_info(self):
        super().display_info()
        print("Research Topic:", self.research_topic)

    # Method Overriding
    def get_student_type(self):
        return "Graduate Student"


# Creating Objects
student1 = UndergraduateStudent(
    "Rahim", "UG101", "rahim@gmail.com",
    21, "Computer Science", "3rd Semester", 85
)

student2 = GraduateStudent(
    "Karim", "GR201", "karim@gmail.com",
    25, "Computer Science", "Artificial Intelligence", 90
)


# Displaying Student Information
student1.display_info()
print("Student Type:", student1.get_student_type())
student1.calculate_result()

student2.display_info()
print("Student Type:", student2.get_student_type())
student2.calculate_result(80, 85, 90)


# Polymorphism
print("\n--- Polymorphism Demonstration ---")

students = [student1, student2]

for student in students:
    print(student.name, ":", student.get_student_type())
