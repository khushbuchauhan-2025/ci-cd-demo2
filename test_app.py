
from app import (
    add_student,
    calculate_grade,
    check_result,
    calculate_average
)


def test_add_student():
    student = add_student("Rahul", 85)

    assert student["name"] == "Rahul"
    assert student["marks"] == 85


def test_calculate_grade():
    assert calculate_grade(95) == "A"
    assert calculate_grade(80) == "B"
    assert calculate_grade(65) == "C"
    assert calculate_grade(45) == "D"
    assert calculate_grade(30) == "F"


def test_check_result():
    assert check_result(80) == "PASS"
    assert check_result(30) == "FAIL"


def test_calculate_average():
    assert calculate_average([80, 90, 70]) == 80
