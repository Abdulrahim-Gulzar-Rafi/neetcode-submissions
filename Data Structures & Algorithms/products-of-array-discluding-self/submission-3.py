class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix_prod = n * [1]
        suffix_prod = n * [1]

        prod, prod2 = 1, 1
        j = n-1
        for i in range(n):
            if i > 0:
                prefix_prod[i] = prod
            prod *= nums[i]

            if j < n-1:
                suffix_prod[j] = prod2
            prod2 *= nums[j]

            j -= 1

        for i in range(n):
            prefix_prod[i] *= suffix_prod[i]
        
        return prefix_prod
            

