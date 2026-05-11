def calculate_average(numbers: list[float]) -> float:
    total = 0.0
    for num in numbers:
        total += num
    return total / len(numbers)


def get_user_name(user):
    return user["name"].upper()
