def isAutomorphic(num):
    if num<0:
        return False
    count=len(str(num))
    squre=num**2
    return num == (squre %(10**count))

print(isAutomorphic(7))