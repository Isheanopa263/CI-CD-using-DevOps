import pytest
from grade import calculate_grade

def test_grade_A():
    assert calculate_grade(95)=='A'
    assert calculate_grade(100)=='A'

def test_grade_B():
    assert calculate_grade(89)=='B'

def test_grade_F():
    assert calculate_grade(49)=='F'