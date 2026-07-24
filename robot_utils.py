import numpy as np

def calculate_speed(left_wheel, right_wheel):
    return (left_wheel + right_wheel) / 4

def is_obstacle_close(distance, threshold=0.3):
    if distance < threshold:
        return True
    return False

def calculate_average_sensor(sensor_values):
    return np.mean(sensor_values)
