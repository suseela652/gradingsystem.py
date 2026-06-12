def get_grade(marks):
    if marks < 0 or marks > 100:
        return "Invalid marks"
    elif marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


try:
    marks = float(input("Enter your marks (0-100): "))
    grade = get_grade(marks)
    print("Your grade is:", grade)
except ValueError:
    print("Invalid input! Please enter a number.")