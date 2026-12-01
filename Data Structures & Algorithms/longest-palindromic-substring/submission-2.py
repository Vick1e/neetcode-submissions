class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        res = ""

        def helper(left,right):
            while left >= 0 and right < n and s[left] == s[right]:
                left -= 1
                right += 1

            return s[left+1:right]

        for i in range(n):
            odd = helper(i,i)
            even = helper(i, i+1)
            res = max(res,odd,even,key = len)

        return res
