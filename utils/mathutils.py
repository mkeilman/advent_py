"""Math utilities
"""

import functools

def sign(val):
    """Returns the sign of the given value. Similar to numpy

    Args:
        val (number): a numeric value

    Returns:
        (int): the sign of the value (-1, 1, or 0)
    """
    return -1 if val < 0 else (1 if val > 0 else 0)
    
def sum(arr, init_val=0):
    """Returns the sum of the values in the given array

    Args:
        arr (number[]): array of numeric values
        init_val (number): an initial value to begin the sum

    Returns:
        (number): the sum
    """
    return functools.reduce((lambda x, y: x + y), arr, init_val)

def product(arr, init_val=1):
    """Returns the product of the values in the given array

    Args:
        arr (number[]): array of numeric values
        init_val (number): an initial value to begin the product

    Returns:
        (number): the product
    """
    return functools.reduce((lambda x, y: x * y), arr, init_val)


def taxicab_dist(coord1, coord2):
    """Returns the taxicab distance between two coordinates

    Args:
        coord1 (number[]): colection of integer values
        coord2 (number[]): colection of integer values

    Returns:
        (number): integer distance
    """
    if not len(coord1) or not len(coord2):
        raise ValueError(f"coods must have dimension > 0: c1 {len(coord1)}; / c2 {len(coord2)}")
    if len(coord1) != len(coord2):
        raise ValueError(f"coods must have equal dimension > 0: {len(coord1)} != {len(coord2)}")
    t = 0
    for i in range(len(coord1)):
        t += abs(coord1[i] - coord2[i])
    return t
