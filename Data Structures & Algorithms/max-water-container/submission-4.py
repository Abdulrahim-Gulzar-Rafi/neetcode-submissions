class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        l, r = 0, n-1
        max_area = 0
        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            max_area = max(max_area, area)
            if heights[l] > heights[r]:
                r -= 1
            elif heights[r] > heights[l]:
                l += 1
            else:
                if l+1 < r and r-1 > l:
                    if heights[l+1] > heights[r-1]:
                        l += 1
                    elif heights[r-1] > heights[l+1]:
                        r -= 1
                    else:
                        l += 1
                        r -= 1
                else:
                    break
        return max_area