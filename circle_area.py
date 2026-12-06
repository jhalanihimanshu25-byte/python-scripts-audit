import math

def circle_area(radius: float) -> float:
    """Return the area of a circle."""
    return math.pi * radius * radius

print(f"Area = {circle_area(5):.2f}")