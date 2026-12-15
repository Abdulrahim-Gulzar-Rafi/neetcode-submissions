class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n = 500
        for i in strs:
            n = min(n, len(i))
        longest = ""
        for i in range(n):
            firstseen = strs[0][i]
            for s in strs:
                if s[i] != firstseen:
                    return longest
            longest += firstseen
        return longest
                