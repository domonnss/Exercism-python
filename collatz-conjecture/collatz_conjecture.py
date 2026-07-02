"""return the steps from number to 1 using Collatz Conjecture"""


def steps(number):
    """
    parameters:
        number(int): start number
    return:
        steps from start number to 1
    function:
        return the steps from start number to 1 using Collatz Conjecture
    """
    if number <= 0:
        raise ValueError("Only positive integers are allowed")
    step_now = 0
    while number != 1:
        if number % 2 == 0:
            number /= 2
        else:
            number = number * 3 + 1
        step_now += 1
    return step_now
