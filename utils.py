from typing import List


def calculate_average(numbers: List[float]) -> float:
    """Calculate the average of an array of floats.
    
    Args:
        numbers: A list of float values
        
    Returns:
        float: The average of the input array
    """
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def get_user_name(user):
    return user["name"].upper()
