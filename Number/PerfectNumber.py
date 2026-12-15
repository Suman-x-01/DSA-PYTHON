def isPerfectNumber(num):
    lst=[]
    for i in range(1,int(num/2)+1):
        if num%i==0:
            lst.append(i)
    if sum(lst)==num:
        return True
    else:
        return False

print(isPerfectNumber(8))
