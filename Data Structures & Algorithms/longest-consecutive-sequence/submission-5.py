class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st = set(nums)
        max_count = 0
        for i in range(len(nums)):
            if nums[i]-1 not in st:
                count = 0
                while nums[i] in st:
                    nums[i] += 1
                    count += 1
                max_count = max(max_count, count)
        return max_count
