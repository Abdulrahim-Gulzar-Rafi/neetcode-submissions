class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)
        count = 0
        uniques = list()
        i = 0
        while i < n:
            count += 1
            uniques.append(nums[i])
            if i + 1 < n:
                while i + 1 < n and nums[i] == nums[i + 1]:
                    i += 1
            i += 1

        i = 0
        for elem in uniques:
            nums[i] = elem
            i += 1
        nums = nums[:count]

        return count

