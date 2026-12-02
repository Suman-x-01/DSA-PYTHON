class Solution:
    def reverse(self, num1: int) -> int:
        sign: int = -1 if num1 < 0 else 1
        total: int = 0
        num1 = abs(num1)
        while num1 > 0:
            rem: int = num1 % 10
            total = (total * 10) + rem
            num1: int = num1 // 10

        total = total * sign

        if total < -(2**31) or total > (2**31) - 1:
            return 0
        return total


s=Solution()

print(s.reverse(-321))