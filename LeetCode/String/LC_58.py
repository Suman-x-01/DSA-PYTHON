class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        count:int=0

        str=s.strip()
        n=len(str)
        i=n

        while n>0 and str[i]!=0:
            count+=1
            i-=1
        return count
