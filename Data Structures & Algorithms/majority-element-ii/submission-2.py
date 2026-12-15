class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        cands = {}
        for i in nums:
            cands[i] = 1
        for i in range(2, n):
            if nums[i] not in cands:
                for j in cands:
                    cands[j] -= 1
                    if cands[j] == 0:
                        del cands[j]
                        cands[nums[i]] = 1
                        break
            else:
                cands[nums[i]] += 1

        ans = list(set(cands.keys()))

        cands = {}
        for i in ans:
            cands[i] = 0
        for i in nums:
            if i in cands:
                cands[i] += 1

        for i in ans:
            if cands[i] <= n / 3:
                del cands[i]

        return list(set(cands.keys()))
