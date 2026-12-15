def isarmstrong(num:int):
    n=num
    # count the length of words
    power=len(str(num))
    total=0
    while n>0:
        temp=n%10
        total+=(temp**power)
        n//=10
    return total==num
print(isarmstrong(153))
        