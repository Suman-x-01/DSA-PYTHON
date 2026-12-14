num = 12321

divisor = 1

# Find the divisor
while num // divisor >= 10:
    divisor *= 10

while num > 0:

    first = num // divisor
    last = num % 10

    if first != last:
        print("Not Palindrome")
        break

    # Remove first and last digits
    num = (num % divisor) // 10

    # Reduce divisor by two decimal places
    divisor //= 100

else:
    print("Palindrome")