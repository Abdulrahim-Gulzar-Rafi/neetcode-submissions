class Solution:
    def validPalindrome(self, s: str) -> bool:
        if s == s[::-1]:
            return True
        n = len(s)
        l = 0
        r = n - 1

        while l <= r:
            if s[l] != s[r]:
                newls = s[:l] + s[l+1:]
                if newls == newls[::-1]:
                    return True
                newrs = s[:r] + s[r+1:]
                if newrs == newrs[::-1]:
                    return True
                return False
            l += 1
            r -= 1

        return True

