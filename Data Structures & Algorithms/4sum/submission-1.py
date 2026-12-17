class Solution:
    nums = []
    n: int = 0
    def threeSum(self, l, target) -> list[list[int]]:
        self.nums.sort()
        result = []

        for i in range(l, self.n - 2):

            left, right = i + 1, self.n - 1
            needed = target - self.nums[i]

            while left < right:
                pair_sum = self.nums[left] + self.nums[right]

                if pair_sum == needed:
                    result.append([self.nums[i], self.nums[left], self.nums[right]])
                    left += 1
                    right -= 1

                    # Skip duplicate values for left and right pointers
                    while left < right and self.nums[left] == self.nums[left - 1]:
                        left += 1
                    while left < right and self.nums[right] == self.nums[right + 1]:
                        right -= 1
                elif pair_sum < needed:
                    left += 1
                else:
                    right -= 1

        return result

    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        self.nums = nums
        i = 0
        self.n = len(nums)
        answers = list()
        while i < self.n-3:
            tofind = target - nums[i]
            found = self.threeSum(i+1, tofind)
            if found is not None and len(found) > 0:
                for elem in found:
                    if elem is not None and len(elem) > 0:
                        elem.append(nums[i])
                        if elem not in answers:
                            answers.append(elem)
            i += 1
        return answers
