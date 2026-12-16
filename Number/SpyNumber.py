import math
def isSpy(num):
    lst = [int(d) for d in str(num)]
    return num>0 and sum(int(d) for d in str(num))==math.prod(lst)

print(isSpy(1124))