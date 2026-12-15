class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        words = sorted(words, key=len)
        n = len(words)
        answer = []
        for i in range(n):
            for j in range(i+1, n):
                if words[i] in words[j]:
                    answer.append(words[i])
                    break
        return answer
