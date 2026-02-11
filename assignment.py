# ---------------------------
# Variables and Data Types
# ---------------------------
name = input("Enter your name: ")
print("Name:", name)
print("Type of name:", type(name))

age = float(input("Enter your age: "))
print("Age:", age)
print("Type of age:", type(age))

marks = float(input("Enter your marks: "))
print("Marks:", marks)
print("Type of marks:", type(marks))

email = input("Enter your email: ")
print("Email:", email)
print("Type of email:", type(email))

# ---------------------------
# Operators
# ---------------------------
bonus = marks * 0.10
total_marks = bonus + marks
print("Total marks (including bonus):", total_marks)

def check_marks(total):
    if total >= 50:
        print("Passed")
    else:
        print("Failed")

check_marks(total_marks)

# ---------------------------
# Conditional Statements
# ---------------------------
if total_marks >= 80:
    print("Grade: A")
elif total_marks >= 70:
    print("Grade: B")
elif total_marks >= 60:
    print("Grade: C")
elif total_marks >= 50:
    print("Grade: D")
else:
    print("Grade: F")

# ---------------------------
# Loop Example
# ---------------------------
i = 0
while i < 3:
    i += 1
    temp_name = input(f"Enter name {i}: ")
    print("You entered:", temp_name)

# ---------------------------
# Function to calculate grade
# ---------------------------
def calculate_grade(marks):
    if marks >= 80:
        return 'A'
    elif marks >= 70:
        return 'B'
    elif marks >= 60:
        return 'C'
    elif marks >= 50:
        return 'D'
    elif marks >= 40:
        return 'E'
    else:
        return 'F'

print("Grades examples:")
print("80 ->", calculate_grade(80))
print("70 ->", calculate_grade(70))
print("60 ->", calculate_grade(60))
print("50 ->", calculate_grade(50))
print("40 ->", calculate_grade(40))

# ---------------------------
# Polymorphism Example
# ---------------------------
class RegularStudent:
    def __init__(self, fee, months):
        self.fee = fee
        self.months = months

    def calculate_fees(self):
        return self.fee * self.months


class ScholarshipStudent:
    def __init__(self, fee, months):
        self.fee = fee
        self.months = months

    def calculate_fees(self):
        return self.fee * self.months


# Creating objects
s1 = RegularStudent(15000, 3)
s2 = ScholarshipStudent(10000, 3)

print("Regular Student Fees:", s1.calculate_fees())
print("Scholarship Student Fees:", s2.calculate_fees())

# ---------------------------
# Email Validation
# ---------------------------
from validation import validate_email

email_input = input("Enter your email address: ")

if validate_email(email_input):
    print("Valid email")
else:
    print("Invalid email")

# Exception handling
from validation import validate_email

# ---------------------------
# Age and Marks Validation
# ---------------------------
try:
    age = float(input("Enter your age: "))
    if age <= 0 or age > 120:
        raise ValueError("Age must be between 1 and 120")

    marks = float(input("Enter your marks: "))
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")

except ValueError as e:
    print("Error:", e)
    age = None
    marks = None

# ---------------------------
# Email Validation
# ---------------------------
try:
    email_input = input("Enter your email address: ").strip()
    if not email_input:
        raise ValueError("Email cannot be empty")
    if not validate_email(email_input):
        raise ValueError("Invalid email format")
    print("Valid email:", email_input)
except ValueError as e:
    print("Error:", e)

# ---------------------------
# Division Example
# ---------------------------
try:
    divisor = float(input("Enter a number to divide your marks by: "))
    result = marks / divisor
    print("Division result:", result)
except ZeroDivisionError:
    print("Error: Cannot divide by zero")
except TypeError:
    print("Error: Marks are invalid, cannot divide")
except ValueError:
    print("Error: Invalid input for divisor")
