class Solution:
    def validPalindrome(self, s: str) -> bool:
        if s == s[::-1]:
            return True
        n = len(s)
        l = 0
        r = n - 1

        def continuepalindromesearch(l: int, r: int) -> bool:
            while l <= r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        while l <= r:
            if s[l] != s[r]:
                if continuepalindromesearch(l+1, r) or continuepalindromesearch(l, r-1): return True
                else: return False
            l += 1
            r -= 1

        return True
