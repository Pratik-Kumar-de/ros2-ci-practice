import pytest
from robot_utils import calculate_speed, is_obstacle_close, calculate_average_sensor

def test_speed_equal_wheels():
    assert calculate_speed(1.0, 1.0) == 1.0

def test_speed_different_wheels():
    assert calculate_speed(2.0, 0.0) == 1.0

def test_obstacle_close():
    assert is_obstacle_close(0.2) == True

def test_obstacle_far():
    assert is_obstacle_close(0.5) == False

def test_average_sensor():
    assert calculate_average_sensor([1.0, 2.0, 3.0]) == 2.0