class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        sum = 0
        n = len(nums)
        for i in range(n):
            for j in range(i+1, n+1):
                subarray = nums[i: j]
                subarray_set = set(nums[i: j])
                sum += (len(subarray_set) ** 2)
        return sum
