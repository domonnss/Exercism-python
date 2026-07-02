def is_armstrong_number(number):
    """
    parameters:
        number(int): number to be judged
    return:
        is armstrong number, return True
        is not armstrong number, return False
    function:
        judge the input number is armstrong number or not
    """
    count, temp = 0, number
    digits = []
    while temp != 0:
        digits.append(temp % 10)
        temp //= 10
        count += 1
    calculate_total = 0
    for ele in digits:
        calculate_total += pow(ele, count)
    return calculate_total == number
