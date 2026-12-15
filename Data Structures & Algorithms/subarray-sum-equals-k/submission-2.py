class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        sums_mp = {}
        sum = 0
        sums_mp[0] = 1
        count = 0
        for i in range(n):
            sum += nums[i]
            if sum - k in sums_mp:
                count += sums_mp[sum - k]
            sums_mp[sum] = 1 if sum not in sums_mp else sums_mp[sum] + 1
        
        return count
            
                  
