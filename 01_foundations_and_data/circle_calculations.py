def calculate_diameter_circle(radius: float) -> float:
    '''
    Calculate the diameter of a circle given its radius.

    Args:
        radius (float): The radius of the circle.

    Returns:
        float: The diameter of the circle, or -1 if the radius is negative.
    '''
    if radius < 0:
        return -1   
    diameter = 2 * radius
    return diameter

print(calculate_diameter_circle(-3))