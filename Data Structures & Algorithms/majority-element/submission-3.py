class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        cand, count = nums[0], 0

        for i in nums:
            count = count + 1 if i == cand else count - 1
            if count == 0:
                cand = i
                count = 1
        return cand