def isSunnyNumber(num):
    n=num+1
    for i in range(1,int(n/2)):
        if i*i==(num+1):
            return True
        
    return False

print(isSunnyNumber(8))