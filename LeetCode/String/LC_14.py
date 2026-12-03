class Solution:
    def longestCommonPrefix(self, strs):

        if len(strs) == 0:
            return ""

        s = strs[0]

        for i in range(1, len(strs)):

            while strs[i].find(s) != 0:
                s = s[:-1]

                if s == "":
                    return ""

        return s