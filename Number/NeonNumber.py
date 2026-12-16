def isNeon(num:int):
    # if num<0:
    #     return False
    # squre=num*num
    # temp=squre
    # total=0
    # while temp>0:
    #     ld=temp%10

    #     total+=ld
    #     temp//=10
    #     print("total= ",total," temp= ",temp)
    # return total==num

    # or 

    return num>0 and sum(int(d) for d in str(num*num))==num

print(isNeon(8))