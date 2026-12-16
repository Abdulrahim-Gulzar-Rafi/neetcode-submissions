class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n = len(word1)
        n2 = len(word2)

        i = 0
        j = 0
        news = ""
        while i < min(n, n2):
            news += word1[i] + word2[j]
            j += 1
            i += 1
        if j < n2:
            news += word2[j:]
        elif i < n:
            news += word1[i:]

        return news