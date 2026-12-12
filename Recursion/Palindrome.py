

# plindrome using recurion
# def palindrome(s,left, right):
#     if left>=right:
#         return True
#     if s[left]!=s[right]:
#         return False
#     return palindrome(s,left+1, right-1)

# s="abba"
# n=len(s)
# print(palindrome(s,0,n-1))


# palindrome using normal iteration

def palindrome2(string):
    n=len(string)
    l=0
    r=n-1

    while l<=r:
        if string[l]==string[r]:
            l+=1
            r-=1
        else:
            return False

    return True
print(palindrome2("asba"))