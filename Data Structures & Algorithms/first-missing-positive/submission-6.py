class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        correct = range(1, n+1)
        st = set(nums)
        for i in correct:
            if i not in st:
                return i
        return correct[-1] + 1
