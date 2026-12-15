def strongNumber(num: int):
    n = num
    total = 0
    while n > 0:
        lastDigit = n % 10
        total += fact(lastDigit)
        n //= 10
    return total == num


def fact(num):
    if num == 0 or num == 1:
        return 1
    return num * fact(num - 1)


print(strongNumber(145))
