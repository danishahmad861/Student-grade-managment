
class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)      # Calling Parent Constructor
        self.roll_no = roll_no
        self.marks = []

   
    def add_mark(self, mark):
        self.marks.append(mark)
    def calculate_average(self):
        if len(self.marks) == 0:
            return 0
        return sum(self.marks) / len(self.marks)

    def calculate_grade(self):
        avg = self.calculate_average()

        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"

    def display(self):
        print("\n------ Student Information ------")
        print("Name      :", self.name)
        print("Roll No   :", self.roll_no)
        print("Marks     :", self.marks)

        if len(self.marks) > 0:
            print("Average   :", round(self.calculate_average(), 2))
            print("Grade     :", self.calculate_grade())
        else:
            print("Average   : No Marks")
            print("Grade     : N/A")


students = []


def add_student():
    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")

    student = Student(name, roll)
    students.append(student)

    print("\nStudent Added Successfully!\n")


def add_marks():
    if len(students) == 0:
        print("\nNo Students Found.\n")
        return

    roll = input("Enter Roll Number: ")

    for student in students:
        if student.roll_no == roll:

            n = int(input("How many marks do you want to add? "))

            for i in range(n):
                mark = float(input(f"Enter Mark {i+1}: "))
                student.add_mark(mark)

            print("\nMarks Added Successfully!\n")
            return

    print("\nStudent Not Found!\n")


def display_students():
    if len(students) == 0:
        print("\nNo Students Available.\n")
        return

    for student in students:
        student.display()

while True:

    print("\n==============================")
    print(" STUDENT GRADE MANAGER ")
    print("==============================")
    print("1. Add Student")
    print("2. Add Marks")
    print("3. Display Students")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        add_marks()

    elif choice == "3":
        display_students()

    elif choice == "4":
        print("\nThank You for Using Student Grade Manager!")
        break

    else:
        print("\nInvalid Choice! Please Try Again.")