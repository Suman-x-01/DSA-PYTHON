def HarshadNumber(num):
    total = sum(int(digit) for digit in str(num))
    return num % total == 0


print(HarshadNumber(20))
