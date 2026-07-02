def valid_triangle(sides):
    a, b, c = sides
    return a > 0 and b > 0 and c > 0 and a + b >= c and a + c >= b and b + c >= a


def equilateral(sides):
    if valid_triangle(sides):
        return len(set(sides)) == 1
    return False


def isosceles(sides):
    if valid_triangle(sides):
        return len(set(sides)) <= 2
    return False


def scalene(sides):
    if valid_triangle(sides):
        return len(set(sides)) == 3
    return False
