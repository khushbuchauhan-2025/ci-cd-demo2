
def add_student(name, marks):
    return {
        "name": name,
        "marks": marks
    }


def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"


def check_result(marks):
    if marks >= 40:
        return "PASS"
    return "FAIL"


def calculate_average(marks):
    return sum(marks) / len(marks)


if __name__ == "__main__":
    student = add_student("Rahul", 85)

    print("Student Details:", student)
    print("Grade:", calculate_grade(85))
    print("Result:", check_result(85))

    marks = [85, 90, 78, 92]
    print("Average Marks:", calculate_average(marks))
