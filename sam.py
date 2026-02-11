from validation import validate_email, validate_phone

# ---------------- FUNCTIONS ----------------
def calculate_bonus(marks):
    return marks * 0.10

def calculate_grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "Fail"


# ---------------- CLASSES ----------------
class Student:
    def __init__(self, name, age, marks, email):
        self.name = name
        self.age = age
        self.__marks = marks   # private attribute
        self.email = email

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if marks >= 0:
            self.__marks = marks

    def calculate_fees(self):
        return 1000


class RegularStudent(Student):
    def calculate_fees(self):
        return 1000


class ScholarshipStudent(Student):
    def calculate_fees(self):
        return 500


# ---------------- MAIN PROGRAM ----------------
students = []

for i in range(3):
    print(f"\nEnter details for student {i + 1}")

    try:
        name = input("Name: ")
        age = int(input("Age: "))
        marks = float(input("Marks: "))
        email = input("Email: ")
        phone = input("Phone: ")

        if not validate_email(email):
            raise ValueError("Invalid email format")

        if not validate_phone(phone):
            raise ValueError("Invalid phone number")

        student = RegularStudent(name, age, marks, email)
        students.append(student)

        bonus = calculate_bonus(marks)
        total_marks = marks + bonus
        grade = calculate_grade(total_marks)

        print("\n--- Student Summary ---")
        print("Name:", name)
        print("Age:", age, "| Type:", type(age))
        print("Marks:", marks, "| Type:", type(marks))
        print("Email:", email, "| Type:", type(email))
        print("Bonus Marks:", bonus)
        print("Total Marks:", total_marks)
        print("Grade:", grade)
        print("Fees:", student.calculate_fees())

    except ValueError as e:
        print("Error:", e)

    except ZeroDivisionError:
        print("Division by zero error occurred")

print("\nProgram finished successfully ✅")



