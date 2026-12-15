class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        n = len(nums)
        max_count = 0
        for i in range(n):
            count = 0
            if nums[i] == 1:
                count = 1
                while nums[i] == 1 and i +1 < n and nums[i +1] == nums[i]:
                    count += 1
                    i += 1
            max_count = max(max_count, count)
        max_count = max(max_count, count)
        return max_count