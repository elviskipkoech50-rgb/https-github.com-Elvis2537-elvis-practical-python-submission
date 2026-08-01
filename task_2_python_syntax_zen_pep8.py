"""
TASK 2: Python Syntax, Zen of Python & PEP 8

This script demonstrates:
- The Zen of Python
- PEP 8 naming and indentation
- Single-line comments and a multi-line docstring
- snake_case variables
- Different types of variable assignment
"""

# TASK 2(a): Run this separately in the Python shell:
# import this
#
# Two principles of the Zen of Python:
# 1. Readability counts - Python code should be easy to read and understand.
# 2. Explicit is better than implicit - code should clearly show what it is doing.

# TASK 2(b): PEP 8 example
# Indentation uses 4 spaces, names use snake_case, and lines are kept short.

student_name = "Elvis Kipkoech"
student_age = 21

if student_age >= 18:
    print(f"{student_name} is an adult.")


# TASK 2(c): Single-line comment and multi-line docstring
# This is a single-line comment.

def display_student():
    """
    This is a multi-line docstring.
    It describes what the function does.
    """
    print("Student:", student_name)
    print("Age:", student_age)


display_student()


# TASK 2(d): Variables using snake_case naming
first_name = "Elvis"
last_name = "Kipkoech"
course_name = "Computer Science"
student_year = 4

print(first_name, last_name)
print(course_name)
print("Year:", student_year)


# TASK 2(e): Three different variable assignments

# 1. Simple assignment
university = "Cooperative University"

# 2. Multiple assignment
city, country = "Nairobi", "Kenya"

# 3. Chained assignment
assignment_status = submission_status = "Completed"

print("University:", university)
print("City:", city)
print("Country:", country)
print("Assignment:", assignment_status)
print("Submission:", submission_status)
