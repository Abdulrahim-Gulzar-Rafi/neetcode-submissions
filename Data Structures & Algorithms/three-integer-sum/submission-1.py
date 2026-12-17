class Solution:
    nums = list()
    def twoSum(self, target: int, l:int, r) -> list[int]:
        mp = dict()
        answers = list()
        while l <= r:
            tofind = target - self.nums[l]
            if tofind in mp:
                answers.append([tofind, self.nums[l]])
            mp[self.nums[l]] = l
            l += 1
        return answers

    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        self.nums = nums
        i = 0
        target = 0
        answers = []

        while i < n-2:
            candidate = nums[i]
            found = self.twoSum(target - candidate, i+1, n-1)
            for j in found:
                j.append(candidate)
                j = sorted(j)
                if j not in answers:
                    answers.append(j)
            i += 1
        return answers
