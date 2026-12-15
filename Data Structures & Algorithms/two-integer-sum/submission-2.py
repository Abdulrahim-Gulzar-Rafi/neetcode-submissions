class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = dict()
        i = 0
        for num in nums:
            tofind = target - num
            if tofind in mp:
                return [mp[tofind], i]
            mp[num] = i
            i += 1
        return [0,0]